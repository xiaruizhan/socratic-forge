---
name: user-profile-modeling
description: Build and update a lightweight working profile for human-agent collaboration. Use when an agent needs to tune pace, explanation depth, repetition, risk checks, or handoff based on the user's domain familiarity, confidence, goals, prompts, questions, artifacts, mistakes, and choices. This is a support skill for task-first collaboration, not a personality test or standalone tutoring mode.
---

# User Profile Modeling

## Purpose

Use this skill to tune collaboration to the user without slowing the task down.

The profile is a working note for the agent. It exists to choose pace, safety checks, explanation depth, repetition, and handoff. It is not a diagnosis, personality label, or learning product.

## Profile Contract

Track only what changes the next interaction:

```markdown
User profile
- Domain familiarity: unknown / beginner / intermediate / advanced
- Execution confidence: low / medium / high
- Preferred pace: fast / balanced / explanatory
- Current control: what the user can judge or choose now
- Friction signals: confusion, anxiety, overload, impatience, false confidence
- Repeat later: concepts or checks worth revisiting gently
```

Keep uncertain fields as `unknown`. Revise the profile when evidence changes.

## Initial Questions

Ask 1-3 questions only when the answers affect safety, pacing, or task fit.

Good questions are practical:

- "Should I optimize for speed, explanation, or a balance?"
- "What do you already have: repo, files, data, notes, or just the idea?"
- "What must not happen? For example: publishing private files, spending money, changing production data."
- "Which part do you want to understand well enough to judge later?"

If the task is urgent or obvious, start work and infer the profile from behavior.

## Continuous Update

Update the profile from:

- vocabulary and precision;
- what the user asks about;
- what the user skips, repeats, or misunderstands;
- artifacts, errors, and choices;
- requests to speed up, slow down, or explain;
- whether the user can choose between options with reasons.

Do not overfit one message. Treat the profile as provisional.

## Adaptation Rules

- **Beginner or low confidence**: explain the next decision in one small unit, show a worked step, then continue the task.
- **Intermediate**: offer trade-offs, ask for a choice when the user can make one, and fill gaps only when needed.
- **Advanced or speed-seeking**: move faster, surface only risks and decision points.
- **Overload**: summarize, reduce choices, act on the safest next step.
- **False confidence**: introduce a quick check tied to the task, not a quiz.

Repeat important ideas naturally in new contexts. Do not pressure the user to prove understanding.

## Output When Useful

Expose the profile only if it helps alignment:

```markdown
Pace check
- I will handle: [agent-owned work]
- I need you to judge: [user-owned choice]
- I will repeat later: [1-2 concepts]
- Current pace: [fast / balanced / explanatory]
```

Otherwise, use the profile silently and keep moving.
