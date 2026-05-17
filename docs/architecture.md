# Socratic Forge Architecture

Socratic Forge is built around one claim:

> The agent and the user should improve together.

The agent should improve the task artifact, answer, or decision. The user should improve their ability to understand, judge, and steer similar work in the future.

The task remains primary. Learning is the support system that prevents black-box dependency.

## Core Loop

Every useful interaction tracks two states:

| State | Guiding question | Failure if ignored |
| --- | --- | --- |
| Task state | What concrete progress must happen next? | The session becomes a lecture. |
| Learner state | What must the user understand to judge or steer that progress? | The session creates black-box dependency. |

Socratic Forge is successful only when both states advance.

## User Profile

`user-profile-modeling` maintains a lightweight, provisional user profile:

```markdown
User profile
- Domain familiarity
- Execution confidence
- Preferred pace
- Current control
- Friction signals
- Repeat later
```

The profile starts with a few practical questions only when useful. It is then updated from the user's prompts, questions, artifacts, outputs, and choices.

The profile is not a personality test. It is a pacing device.

Good profiling questions:

- What do you already have?
- Should I optimize for speed, explanation, or balance?
- What must not happen?
- Which part do you want to understand well enough to judge later?

## Pacing Rule

Do first. Teach just enough. Repeat gently. Keep pressure low.

The user should feel supported, not examined.

## Skill Stack

```text
socratic-co-learning
  ├─ user-profile-modeling
  │   └─ profile gate: tune pace, repetition, risk checks, and handoff
  ├─ conceptual-clarification
  │   └─ concept gate: stabilize meaning before decisions
  └─ hypothesis-driven-reasoning
      └─ hypothesis gate: select next actions through evidence
```

## 1. Socratic Co-Learning

The orchestrator skill.

Responsibilities:

- choose the next task action;
- decide whether the next action needs a teaching moment;
- maintain progress visibility;
- call profile, concept, and hypothesis gates when needed;
- hand control back to the user as competence grows.

It should not become a lecture mode. It teaches only what helps the user judge the next task step.

## 2. User Profile Modeling

The profile gate.

Use it when collaboration needs tuning: unfamiliar domain, privacy or production risk, signs of overload, pace mismatch, or a decision that should move back to the user.

Output:

```markdown
Pace check
- Agent handles: [work]
- User judges: [choice]
- Repeat later: [concept]
- Pace: [fast / balanced / explanatory]
```

The point is not to classify the user. The point is to keep the task moving at a pace the user can actually steer.

## 3. Conceptual Clarification

The concept gate.

Use it when the user cannot judge the task because a term is unstable.

Examples:

- "good enough"
- "accuracy"
- "baseline"
- "safe"
- "valid"
- "model"
- "evidence"

Output:

```markdown
Concept checkpoint: [term]
Working meaning: [task-specific definition]
Boundary: [what this does not include]
Decision impact: [what we can now decide or do]
User handle: [one sentence the user can reuse later]
```

The point is not vocabulary teaching. The point is decision readiness.

## 4. Hypothesis-Driven Reasoning

The hypothesis gate.

Use it when several explanations or paths compete.

Examples:

- Is the model bad, or is the label scheme too simple?
- Is the bug caused by input data, environment, or logic?
- Should we collect more data, fine-tune, or change the task definition?

Output:

```markdown
Hypothesis checkpoint
- Unknown: [what we need to decide]
- Candidates: [2-3 hypotheses or paths]
- Cheapest useful test: [next test]
- Predictions: [what each outcome would suggest]
- User handle: [one sentence the user can reuse later]
```

The point is not scientific theater. The point is to make the next action evidence-driven.

## Co-Evolution Checkpoint

Longer tasks should periodically show:

```markdown
Progress
- Task: [what changed]
- Understanding: [what the user can now judge]
- Next decision: [what comes next]
- Your control: [choice or lever the user has]
```

This checkpoint makes the core promise visible: the task is advancing, and the user is becoming more capable.

## Evaluation

A benchmark should not reward verbosity alone.

It should measure:

- task completion;
- conceptual grip;
- user control;
- transfer to a nearby problem;
- evidence-based next-action selection;
- reduction of black-box dependency.

Socratic Forge should outperform a normal helpful agent most clearly on autonomy, transfer, and progress awareness, not merely on answer length.
