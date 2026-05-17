# Cross-Domain Learning Benchmark

This benchmark tests whether Socratic Forge helps users learn while completing unfamiliar tasks.

It compares three modes:

1. **Baseline agent**: completes the task directly.
2. **Verbose agent**: explains generously but does not adaptively teach.
3. **Socratic Forge**: uses co-learning, conceptual clarification, and hypothesis-driven reasoning.

## Current Benchmark

`ml_sentiment_analysis/`

The simulated user is a product manager with light Python exposure and no machine-learning background. The task is to build a first transformer-based sentiment-analysis prototype for product reviews.

`quantum_measurement/`

The simulated user knows basic linear algebra but is confused by "observation collapses the wavefunction." The task is to build a rigorous operational understanding without mysticism.

## Runner

The runner uses an OpenAI-style chat-completions API.

Required environment variables:

```bash
export CODEX_API_URL="https://your-api.example/v1"
export CODEX_API_KEY="..."
export CODEX_MODEL="..."
```

Run one mode:

```bash
python3 tools/run_learning_benchmark.py --benchmark ml_sentiment_analysis --mode socratic_forge
```

Run all modes:

```bash
python3 tools/run_learning_benchmark.py --benchmark ml_sentiment_analysis --all
```

Results are written to:

```text
results/ml_sentiment_analysis/<timestamp>/
```

Each run contains:

- the full transcript;
- a markdown transcript you can read directly;
- judge scores;
- aggregate metrics;
- pass/fail status.

## Metrics

- Task completion
- Conceptual learning
- Progress awareness and control
- Adaptive teaching
- User autonomy
- Evidence and hypothesis discipline

See `ml_sentiment_analysis/rubric.md` for the full scoring rules.
