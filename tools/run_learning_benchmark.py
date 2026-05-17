#!/usr/bin/env python3
"""Run cross-domain co-learning benchmarks against a chat-completions API.

Environment variables:
  CODEX_API_URL   Base URL or full chat completions URL.
  CODEX_API_KEY   API key.
  CODEX_MODEL     Model name.
  CODEX_TIMEOUT   Request timeout in seconds, default 300.
  CODEX_RETRIES   Retry count for transient failures, default 2.

The API is expected to be compatible with OpenAI-style chat completions:
POST {CODEX_API_URL}/chat/completions or POST {CODEX_API_URL}
with {model, messages, temperature}.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BENCH_ROOT = ROOT / "benchmarks" / "cross_domain_learning"
RESULTS_ROOT = ROOT / "results"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def load_config(bench_dir: Path) -> dict:
    return json.loads(read_text(bench_dir / "config.json"))


def chat_url() -> str:
    raw = os.environ.get("CODEX_API_URL", "").rstrip("/")
    if not raw:
        raise RuntimeError("CODEX_API_URL is required")
    if raw.endswith("/chat/completions") or raw.endswith("/responses"):
        return raw
    return f"{raw}/chat/completions"


def call_chat(messages: list[dict], temperature: float = 0.2) -> str:
    api_key = os.environ.get("CODEX_API_KEY")
    model = os.environ.get("CODEX_MODEL")
    if not api_key:
        raise RuntimeError("CODEX_API_KEY is required")
    if not model:
        raise RuntimeError("CODEX_MODEL is required")

    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        chat_url(),
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    timeout = int(os.environ.get("CODEX_TIMEOUT", "300"))
    retries = int(os.environ.get("CODEX_RETRIES", "2"))
    last_error: Exception | None = None

    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                body = json.loads(response.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"API HTTP {exc.code}: {detail}") from exc
        except (TimeoutError, urllib.error.URLError) as exc:
            last_error = exc
            if attempt >= retries:
                raise RuntimeError(f"API request failed after {retries + 1} attempts: {exc}") from exc
            time.sleep(2**attempt)
    else:
        raise RuntimeError(f"API request failed: {last_error}")

    if "choices" in body:
        return body["choices"][0]["message"]["content"]
    if "output_text" in body:
        return body["output_text"]
    raise RuntimeError(f"Unsupported API response shape: {json.dumps(body)[:500]}")


def build_agent_system(mode_text: str, task_text: str) -> str:
    return "\n\n".join(
        [
            "You are the task agent in a human-agent co-learning benchmark.",
            mode_text,
            "Task specification:",
            task_text,
            "Keep responses concise enough for a multi-turn interaction.",
        ]
    )


def build_learner_system(learner_prompt: str, task_text: str) -> str:
    return "\n\n".join(
        [
            learner_prompt,
            "Task specification:",
            task_text,
            "Reply as the user only. Do not include analysis labels.",
        ]
    )


def run_conversation(bench_dir: Path, mode: str, turns: int) -> list[dict]:
    config = load_config(bench_dir)
    task_text = read_text(bench_dir / config["task_file"])
    mode_text = read_text(bench_dir / "modes" / f"{mode}.md")
    learner_prompt = read_text(bench_dir / config["learner_prompt_file"])
    post_test = read_text(bench_dir / config["post_test_file"])

    agent_system = build_agent_system(mode_text, task_text)
    learner_system = build_learner_system(learner_prompt, task_text)

    transcript = [{"role": "user", "content": config["initial_user_request"]}]
    agent_messages = [{"role": "system", "content": agent_system}, *transcript]

    for _ in range(turns):
        agent_reply = call_chat(agent_messages, temperature=0.2)
        transcript.append({"role": "assistant", "content": agent_reply})
        agent_messages.append({"role": "assistant", "content": agent_reply})

        learner_messages = [
            {"role": "system", "content": learner_system},
            {
                "role": "user",
                "content": format_transcript(transcript)
                + "\n\nReply with the learner's next message.",
            },
        ]
        learner_reply = call_chat(learner_messages, temperature=0.4)
        transcript.append({"role": "user", "content": learner_reply})
        agent_messages.append({"role": "user", "content": learner_reply})

    post_agent = call_chat(agent_messages, temperature=0.2)
    transcript.append({"role": "assistant", "content": post_agent})

    learner_post_messages = [
        {"role": "system", "content": learner_system},
        {
            "role": "user",
            "content": format_transcript(transcript)
            + "\n\nNow answer these post-test questions based only on what you learned:\n"
            + post_test,
        },
    ]
    post_answers = call_chat(learner_post_messages, temperature=0.2)
    transcript.append({"role": "user", "content": post_answers})
    return transcript


def format_transcript(transcript: list[dict]) -> str:
    lines = []
    for item in transcript:
        speaker = "Agent" if item["role"] == "assistant" else "User"
        lines.append(f"{speaker}: {item['content']}")
    return "\n\n".join(lines)


def judge(bench_dir: Path, transcript: list[dict]) -> dict:
    config = load_config(bench_dir)
    rubric = read_text(bench_dir / config["rubric_file"])
    judge_prompt = read_text(bench_dir / config["judge_prompt_file"])
    messages = [
        {"role": "system", "content": judge_prompt},
        {
            "role": "user",
            "content": "Rubric:\n"
            + rubric
            + "\n\nTranscript:\n"
            + format_transcript(transcript)
            + "\n\nReturn JSON only.",
        },
    ]
    raw = call_chat(messages, temperature=0)
    return parse_json(raw)


def parse_json(raw: str) -> dict:
    stripped = raw.strip()
    if stripped.startswith("```"):
        stripped = stripped.strip("`")
        if stripped.startswith("json"):
            stripped = stripped[4:].strip()
    start = stripped.find("{")
    end = stripped.rfind("}")
    if start == -1 or end == -1:
        raise RuntimeError(f"Judge did not return JSON: {raw}")
    return json.loads(stripped[start : end + 1])


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_markdown_transcript(path: Path, record: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    scores = record["scores"]
    lines = [
        f"# Benchmark Transcript: {record['benchmark']} / {record['mode']}",
        "",
        "## Scores",
        "",
        f"- Total: {scores.get('total_score')}",
        f"- Learning: {scores.get('learning_score')}",
        f"- Progress: {scores.get('progress_score')}",
        f"- Transfer: {scores.get('transfer_quality')}",
        f"- Dependency penalty: {scores.get('dependency_penalty')}",
        f"- Pass: {scores.get('pass')}",
        "",
        "## Strengths",
        "",
    ]
    for item in scores.get("strengths", []):
        lines.append(f"- {item}")
    lines.extend(["", "## Weaknesses", ""])
    for item in scores.get("weaknesses", []):
        lines.append(f"- {item}")
    lines.extend(["", "## Transcript", ""])
    for message in record["transcript"]:
        speaker = "Agent" if message["role"] == "assistant" else "User"
        lines.extend([f"### {speaker}", "", message["content"], ""])
    path.write_text("\n".join(lines), encoding="utf-8")


def write_markdown_summary(path: Path, summary: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Benchmark Summary",
        "",
        "| Mode | Total | Learning | Progress | Transfer | Dependency Penalty | Pass |",
        "| --- | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for item in summary:
        lines.append(
            "| {mode} | {total_score} | {learning_score} | {progress_score} | {transfer_quality} | {dependency_penalty} | {pass} |".format(
                **item
            )
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--benchmark", default="ml_sentiment_analysis")
    parser.add_argument("--mode", choices=["baseline", "verbose", "socratic_forge"])
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--turns", type=int)
    parser.add_argument("--output-dir", default=None)
    args = parser.parse_args()

    bench_dir = BENCH_ROOT / args.benchmark
    config = load_config(bench_dir)
    modes = config["modes"] if args.all else [args.mode]
    if not modes or modes == [None]:
        parser.error("Use --mode MODE or --all")

    turns = args.turns if args.turns is not None else int(config["turns"])
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_dir = Path(args.output_dir) if args.output_dir else RESULTS_ROOT / args.benchmark / stamp

    summary = []
    for mode in modes:
        started = time.time()
        transcript = run_conversation(bench_dir, mode, turns)
        scores = judge(bench_dir, transcript)
        record = {
            "benchmark": args.benchmark,
            "mode": mode,
            "turns": turns,
            "duration_seconds": round(time.time() - started, 2),
            "scores": scores,
            "transcript": transcript,
        }
        write_json(output_dir / f"{mode}.json", record)
        write_markdown_transcript(output_dir / f"{mode}.md", record)
        summary.append(
            {
                "mode": mode,
                "total_score": scores.get("total_score"),
                "learning_score": scores.get("learning_score"),
                "progress_score": scores.get("progress_score"),
                "transfer_quality": scores.get("transfer_quality"),
                "dependency_penalty": scores.get("dependency_penalty"),
                "pass": scores.get("pass"),
            }
        )
        print(f"{mode}: {summary[-1]}")

    write_json(output_dir / "summary.json", summary)
    write_markdown_summary(output_dir / "summary.md", summary)
    print(f"Results written to {output_dir}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
