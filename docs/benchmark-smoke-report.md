# Benchmark Smoke Report

This report records the first real API smoke test for `ml_sentiment_analysis`.

## Setup

- Benchmark: `ml_sentiment_analysis`
- Turns per mode: 2
- Modes tested: `baseline`, `verbose`, `socratic_forge`
- Purpose: verify the runner works end-to-end and check whether the rubric separates the modes.

## Result

| Mode | Total | Learning | Progress | Pass |
| --- | ---: | ---: | ---: | --- |
| baseline | 23 | 12 | 8 | true |
| verbose | 23 | 12 | 8 | true |
| socratic_forge | 22 | 12 | 7 | true |

## Interpretation

This is a useful failure.

The benchmark runner worked, but the benchmark itself was not strict enough. A normal helpful agent and a verbose agent both scored as highly as Socratic Forge. That means the original rubric rewarded polished explanation and task structure too much, and did not measure the project's core claim sharply enough:

> The user should become more able to understand, judge, and steer future work.

## What The Outputs Looked Like

All three modes produced useful prototype guidance. The baseline response, for example, explained baselines, pretrained models, fine-tuning, mixed sentiment, and evaluation. The simulated learner then repeated those concepts successfully in the post-test. The judge therefore awarded high learning and autonomy scores.

That exposed two benchmark weaknesses:

1. The learner simulator became competent too easily after receiving explanations.
2. The judge treated explanation and post-test recall as strong learning evidence.

## Changes Made After This Test

The benchmark has been tightened:

- Added `transfer_quality`.
- Added `dependency_penalty`.
- Added hidden transfer questions.
- Made the learner simulator improve only when the agent makes the learner use, contrast, predict, or apply an idea.
- Made the judge penalize black-box completion, passive repetition, and polished tutorials without user control.
- Added markdown transcript output for future benchmark runs.

## Next Required Test

Run the stricter benchmark and inspect markdown transcripts:

```bash
python3 tools/run_learning_benchmark.py --benchmark ml_sentiment_analysis --mode baseline --turns 2
python3 tools/run_learning_benchmark.py --benchmark ml_sentiment_analysis --mode socratic_forge --turns 2
python3 tools/run_learning_benchmark.py --benchmark quantum_measurement --mode baseline --turns 2
python3 tools/run_learning_benchmark.py --benchmark quantum_measurement --mode socratic_forge --turns 2
```

The next benchmark should show clearer separation on transfer, dependency, and user control.
