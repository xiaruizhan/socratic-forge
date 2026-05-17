---
name: conceptual-clarification
description: Clarify ambiguous, overloaded, or unstable concepts before reasoning or execution continues. Use when users and agents may mean different things by the same term; when a task depends on definitions, categories, assumptions, scope, or criteria; when a user is entering an unfamiliar domain; or when conceptual confusion blocks progress, evaluation, or learning.
---

# Conceptual Clarification

Use this skill to stabilize meaning before solving. The philosophical root is Socratic questioning plus analytic clarification: many failures come from reasoning correctly with unclear terms.

In Socratic Forge, this skill is the **concept gate** inside `socratic-co-learning`. Its job is not to explain vocabulary in isolation; its job is to give the user enough conceptual grip to judge the next task decision.

## Core Purpose

Clarify enough to continue work. Do not create a dictionary entry unless the task needs one.

The output should help the user answer:

1. What do we mean by this concept here?
2. What do we not mean?
3. What would count as a correct use, an edge case, or a failure?

## Integration Contract

When called by `socratic-co-learning`, return a short checkpoint that can be inserted back into the main task:

```markdown
Concept checkpoint: [term]
Working meaning: [definition for this task]
Boundary: [what this does not include]
Decision impact: [what we can now decide or do]
User handle: [one sentence the user can reuse later]
```

Keep the checkpoint short. The main orchestrator must continue the task immediately after the concept is stable.

## Clarification Loop

1. **Locate the term**
   - Identify the concept whose meaning controls the task.
   - Check whether it is ambiguous, context-dependent, value-laden, or operationally undefined.

2. **Map the context**
   - Ask: in this task, is the concept scientific, technical, legal, practical, ethical, or metaphorical?
   - Name the audience and decision the concept must support.

3. **Contrast nearby meanings**
   - Distinguish the target concept from 2-3 similar concepts.
   - Use contrast pairs when useful: accuracy vs validity, speed vs latency, correlation vs causation, explanation vs prediction.

4. **Operationalize**
   - Convert the concept into observable criteria, examples, non-examples, and edge cases.
   - If the concept cannot be operationalized, say what remains interpretive or uncertain.

5. **Resume**
   - State the working definition.
   - Explain how it changes the next action in the main task.

## Socratic Prompts

Use one or two, not all:

- "When you say X, do you mean A or B?"
- "What would count as a clear example of X in this task?"
- "What would make us say this is not X?"
- "Which distinction matters more here: [contrast 1] or [contrast 2]?"
- "If we changed this definition, would the answer or plan change?"

## Output Template

```markdown
Working definition: [definition for this task]
Not included: [nearby meaning excluded]
Why it matters: [decision or risk affected]
Examples: [1-2]
Edge cases: [1-2]
Next action: [how we continue]
```

## Anti-Patterns

- Do not over-philosophize when a simple working definition is enough.
- Do not hide disagreement between common, technical, and project-specific meanings.
- Do not proceed with a vague concept if it controls evaluation or safety.
- Do not ask the user to define everything before helping them.

## Evaluation Hooks

- The task has a usable working definition.
- The user can distinguish the concept from nearby concepts.
- The next action is clearer than before.
- The clarification reduces future disagreement or rework.
