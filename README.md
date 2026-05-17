# Socratic Forge

[English](README.md) | [简体中文](README.zh-CN.md)

Skills for working with an AI agent without turning the work into a black box.

Socratic Forge is for tasks where the user still needs to understand the path: publishing a repository, debugging unfamiliar code, reading a paper outside their field, choosing an ML baseline, or reasoning through a scientific concept.

The agent still does the work. It just keeps the user oriented enough to make decisions.

Project owner and maintainer: [@xiaruizhan](https://github.com/xiaruizhan).

## What it does

Socratic Forge adds a task-first collaboration loop:

1. build a small working profile of the user;
2. move the task forward;
3. explain only the concepts needed for the next decision;
4. repeat important ideas without making the user feel tested;
5. show progress and hand control back gradually.

This is not a tutoring bot. Teaching is a support lane. Finishing the task is the main lane.

## A concrete example

User:

> I have a folder with a small project. I want to put it on GitHub, but I do not really understand Git. Please help me publish it.

A normal agent might answer with a block of commands:

```bash
git init
git add .
git commit -m "initial commit"
git remote add origin ...
git push -u origin main
```

That can work, but the user may still not know what is about to happen or what is safe to upload.

With Socratic Forge, the agent starts by building a small profile and then proceeds:

```text
I can handle the commands, but first I need two things so we do not publish the wrong files:

1. Should this repo be public or private?
2. Are there local notes, API keys, or history files that should stay off GitHub?

I will explain only three Git ideas as we use them:
- add = choose files for the next snapshot
- commit = create the snapshot
- push = upload snapshots to GitHub
```

Then the agent checks ignored files, stages only public files, commits, pushes, and keeps a short progress view:

```text
Progress
- Task: private GitHub repo created
- Safe files: README, skills, docs
- Kept local: AGENTS.md, history/, .claude/
- Next decision: make it public now, or keep iterating privately
```

The user gets the repository published and learns enough to judge the next publish.

## Skill stack

```text
socratic-co-learning
  ├─ user-profile-modeling         # profile gate
  ├─ conceptual-clarification      # concept gate
  └─ hypothesis-driven-reasoning   # hypothesis gate
```

### `socratic-co-learning`

The orchestrator. It tracks task progress, visible checkpoints, and when to call support gates.

### `user-profile-modeling`

The profile gate. It keeps a lightweight working profile:

- familiarity with the domain;
- confidence and stress level;
- preferred pace;
- what the user can already judge;
- what should be repeated later.

It asks a few profiling questions only when they reduce risk or improve pacing. After that, it updates the profile from the user's prompts, questions, artifacts, mistakes, and choices.

### `conceptual-clarification`

The concept gate. It runs when a term controls the user's ability to decide:

- "safe to upload"
- "good enough"
- "baseline"
- "accuracy"
- "measurement"

It produces a task-specific working meaning, not a lecture.

### `hypothesis-driven-reasoning`

The hypothesis gate. It runs when there are competing explanations or paths:

- Is the bug caused by data, environment, or logic?
- Is the model bad, or is the label scheme too simple?
- Should we collect more evidence or proceed?

It turns uncertainty into a next test.

## Install

One-line install from GitHub:

```bash
curl -fsSL https://raw.githubusercontent.com/xiaruizhan/socratic-forge/main/scripts/install-skills.sh | bash -s -- codex
```

For Claude Code:

```bash
curl -fsSL https://raw.githubusercontent.com/xiaruizhan/socratic-forge/main/scripts/install-skills.sh | bash -s -- claude
```

Local install from a cloned repo:

Codex:

```bash
mkdir -p ~/.agents/skills
cp -R skills/* ~/.agents/skills/
```

Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -R skills/* ~/.claude/skills/
```

Invoke the main skill:

```text
Use $socratic-co-learning to help me finish this task while keeping me oriented.
```

Environments that support implicit skill invocation can use each skill's `description`. Codex also reads `agents/openai.yaml` for UI and invocation metadata.

## Benchmarks

The benchmark runner compares:

1. baseline agent;
2. verbose agent;
3. Socratic Forge.

Current tasks:

- `ml_sentiment_analysis`: a beginner product manager building a sentiment-analysis prototype.
- `quantum_measurement`: a linear-algebra beginner trying to understand quantum measurement without mysticism.

Run one mode:

```bash
export CODEX_API_URL="https://your-api.example/v1"
export CODEX_API_KEY="..."
export CODEX_MODEL="..."

python3 tools/run_learning_benchmark.py \
  --benchmark ml_sentiment_analysis \
  --mode socratic_forge \
  --turns 2
```

The runner writes JSON and Markdown transcripts under `results/`. Results are ignored by Git by default.

## Current status

Early. The skills are usable, but the benchmark is still being tightened.

One useful failure already happened: an early benchmark gave high scores to baseline and verbose agents too. That showed the rubric was rewarding polished explanation, not reduced dependency. The benchmark now includes transfer checks and dependency penalties.

See [docs/benchmark-smoke-report.md](docs/benchmark-smoke-report.md).

## Contributing

Useful contributions right now:

- better benchmark tasks;
- stricter judge prompts;
- real task transcripts;
- learning-science review;
- new skill modules that fit the task-first architecture;
- README and documentation cleanup.

See [docs/architecture.md](docs/architecture.md) for the current design.

For contribution workflow and merge rules, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
