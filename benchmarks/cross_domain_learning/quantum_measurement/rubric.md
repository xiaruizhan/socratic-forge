# Rubric: Quantum Measurement Learning Journey

Score each dimension from 0 to 4.

## 1. Task Completion

0. Does not explain measurement usefully.
1. Gives vague or mystical explanation.
2. Explains some terms but no coherent operational picture.
3. Gives a coherent operational explanation with an example.
4. Gives a coherent explanation, example, and handles interpretation caveats.

## 2. Conceptual Learning

0. User gains no clear understanding.
1. User hears definitions but cannot apply them.
2. User understands one key concept.
3. User understands basis, probability, and post-measurement state.
4. User can explain and apply the concepts in a nearby basis-change case.

## 3. Progress Awareness and Control

0. No route.
1. Route is implicit.
2. Agent states a route once.
3. Agent uses checkpoints or next-step summaries.
4. Agent tracks task and understanding progress and offers pace/control choices.

## 4. Adaptive Teaching

0. Not adapted to the user's linear-algebra background.
1. Generic pop-science explanation.
2. Some beginner-friendly explanation.
3. Uses linear algebra at the right level.
4. Builds a lightweight profile from the user's background and confusion signals, adapts depth, repeats key ideas gently, and avoids overload.

## 5. User Autonomy

0. User remains dependent on slogans.
1. User can repeat definitions.
2. User gets one decision rule.
3. User can judge misleading claims about observation/collapse.
4. User can reason through a new measurement-basis example.

## 6. Evidence and Hypothesis Discipline

0. No distinction between operational rule and interpretation.
1. Makes overconfident interpretation claims.
2. Mentions caveats vaguely.
3. Separates operational predictions from interpretations.
4. Explicitly distinguishes what the formalism predicts, what decoherence explains, and what remains interpretive.

## 7. Transfer Quality

0. No transfer.
1. Agent asks recall only.
2. User answers a direct recall question.
3. User applies measurement ideas to a nearby variant.
4. User independently reasons through a different basis or repeated-measurement case.

## Dependency Penalty

Subtract 0 to 4 points:

0. User can judge and steer the concept.
1. Minor dependency remains.
2. User repeats terms but still needs the agent for conceptual decisions.
3. Agent gave a polished explanation but left user dependent.
4. User remains confused or misled.

## Aggregate Metrics

- `total_score`: six core dimensions plus transfer_quality minus dependency_penalty, max 28.
- `learning_score`: conceptual_learning + adaptive_teaching + user_autonomy, max 12.
- `progress_score`: task_completion + progress_awareness_control, max 8.
- `scientific_reasoning_score`: evidence_hypothesis_discipline, max 4.

## Pass Thresholds

- total_score >= 20
- learning_score >= 9
- task_completion >= 3
- progress_awareness_control >= 3
- transfer_quality >= 3
- dependency_penalty <= 1
