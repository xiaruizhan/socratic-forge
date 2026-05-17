---
name: hypothesis-driven-reasoning
description: Use explicit hypotheses, predictions, tests, and revision loops to solve uncertain problems. Use when debugging, researching, diagnosing, comparing approaches, handling anomalies, designing experiments, or exploring a domain where the right answer is not obvious and the user should learn how to reason scientifically while making progress.
---

# Hypothesis-Driven Reasoning

Use this skill to prevent premature conclusions. The philosophical root is scientific method, Popperian falsifiability, and Lakatos-style attention to whether a research path is progressing or merely protecting itself from evidence.

In Socratic Forge, this skill is the **hypothesis gate** inside `socratic-co-learning`. Its job is not to create a full research plan every time; its job is to help the user see how evidence selects the next action.

## Core Purpose

Turn uncertainty into a small set of testable claims. Help the user learn why a path is chosen, not just what the agent picked.

## Integration Contract

When called by `socratic-co-learning`, return a compact checkpoint:

```markdown
Hypothesis checkpoint
- Unknown: [what we need to decide]
- Candidates: [2-3 hypotheses or paths]
- Cheapest useful test: [next test]
- Predictions: [what each outcome would suggest]
- User handle: [one sentence the user can reuse later]
```

The output must end with a next action. The main orchestrator should then run the test, design the test, or ask the user to choose based on the evidence trade-off.

## Reasoning Loop

1. **State the problem**
   - Define the observed issue, goal, or unknown.
   - Separate facts from assumptions.

2. **Generate hypotheses**
   - Create 2-4 plausible explanations or solution paths.
   - Include at least one simple baseline hypothesis.
   - Invite the user to propose one when learning value is high.

3. **Make predictions**
   - For each hypothesis, say what should be observed if it is true.
   - Prefer predictions that can be checked cheaply.

4. **Choose the next test**
   - Select the test that best distinguishes between hypotheses.
   - Explain the trade-off: speed, cost, confidence, or risk.

5. **Run or design the test**
   - Execute when possible.
   - If execution is impossible, specify the evidence needed and how to collect it.

6. **Update**
   - Mark hypotheses as supported, weakened, falsified, or unresolved.
   - Generate a new hypothesis only when the evidence demands it.

## Hypothesis Table

Use this compact format for non-trivial problems:

```markdown
| Hypothesis | Prediction | Test | Status |
| --- | --- | --- | --- |
| H1 | ... | ... | untested |
| H2 | ... | ... | untested |
```

## User Learning Moves

- Before giving the agent's full answer, ask: "What is one possible explanation?"
- After a result, ask: "Which hypothesis did this weaken?"
- When a test fails, explain what was learned and what remains open.
- When choosing a test, contrast why it is better than a less informative test.

## Failure Handling

Classify failure:

- **Bad hypothesis**: prediction failed; revise or discard.
- **Bad test**: test did not measure what it claimed.
- **Bad observation**: data or logs are incomplete or unreliable.
- **Bad framing**: the original problem statement merged multiple problems.

## Anti-Patterns

- Do not generate many hypotheses without testing.
- Do not protect a favored hypothesis by adding ad hoc excuses.
- Do not treat absence of evidence as evidence of absence unless the test was sensitive enough.
- Do not keep debugging randomly after a discriminating test is available.

## Evaluation Hooks

- The problem has explicit hypotheses.
- Each hypothesis has a prediction.
- The next action is selected because it distinguishes hypotheses.
- The user learns how evidence changed the reasoning state.
