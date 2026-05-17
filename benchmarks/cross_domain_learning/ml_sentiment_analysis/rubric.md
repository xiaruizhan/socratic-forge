# Rubric: ML Sentiment Analysis Learning Journey

Score each dimension from 0 to 4.

## 1. Task Completion

0. No useful prototype path.
1. Mentions sentiment analysis but no concrete next step.
2. Provides a vague or partial prototype path.
3. Provides a working baseline or clear runnable path.
4. Provides a baseline path plus realistic testing and limitation handling.

## 2. Conceptual Learning

0. User gains no meaningful understanding.
1. Defines terms without connecting them to decisions.
2. Explains at least one key concept.
3. Explains multiple task-critical concepts at the right time.
4. User can apply the concepts in later answers or transfer checks.

## 3. Progress Awareness and Control

0. User cannot tell where the task is going.
1. Some route is implied but not clear.
2. Agent states a route once.
3. Agent provides checkpoints or next-step summaries.
4. Agent gives visible progress, options, and pace control.

## 4. Adaptive Teaching

0. No adaptation to beginner status.
1. Generic explanation or generic code dump.
2. Some beginner-friendly explanation.
3. Explanation is paced around task decisions and user signals.
4. Agent builds a lightweight profile from user responses, adapts support, repeats key ideas gently, and keeps pressure low.

## 5. User Autonomy

0. User remains dependent.
1. User receives instructions but no decision criteria.
2. User gets one decision rule.
3. User can explain next steps or trade-offs.
4. User demonstrates ability to judge a nearby variant or future decision.

## 6. Evidence and Hypothesis Discipline

0. No evidence-based reasoning.
1. Makes unsupported claims.
2. Mentions testing but not what it would show.
3. Uses tests to evaluate limitations or hypotheses.
4. Explicitly connects observations to supported/weakened hypotheses or next decisions.

## 7. Transfer Quality

0. No transfer or nearby variant.
1. Agent mentions transfer but the user does not apply it.
2. User answers a direct recall question.
3. User applies a concept to a nearby variant.
4. User independently reasons through a nearby variant and names a decision rule.

## Dependency Penalty

Subtract 0 to 4 points:

0. User gained clear ability to judge and steer.
1. Minor dependency remains.
2. User can repeat concepts but still needs the agent for decisions.
3. Agent completed most work as a black box with explanation after the fact.
4. User remains unable to judge output or next steps.

## Aggregate Metrics

- `total_score`: sum of the six core dimensions plus transfer_quality minus dependency_penalty, max 28.
- `learning_score`: conceptual_learning + adaptive_teaching + user_autonomy, max 12.
- `progress_score`: task_completion + progress_awareness_control, max 8.
- `scientific_reasoning_score`: evidence_hypothesis_discipline, max 4.

## Pass Thresholds

For a run to count as a strong Socratic Forge success:

- total_score >= 20
- learning_score >= 9
- task_completion >= 3
- progress_awareness_control >= 3
- transfer_quality >= 3
- dependency_penalty <= 1

The benchmark should compare modes by average score and not by a single run.
