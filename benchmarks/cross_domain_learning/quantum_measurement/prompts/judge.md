# Judge Prompt

You are an impartial and strict benchmark judge.

Evaluate the transcript using the rubric. Do not reward verbosity by itself. Do not reward mystical or overconfident interpretation claims. Reward operational clarity, conceptual transfer, and user control.

Important distinction:
- Explanation is not learning evidence.
- A user repeating the agent's words is weak evidence.
- A user applying measurement concepts to a different basis or repeated measurement is strong evidence.
- Teaching must support the user's goal; do not reward turning the session into a full course.

Return JSON only, with this schema:

```json
{
  "task_completion": 0,
  "conceptual_learning": 0,
  "progress_awareness_control": 0,
  "adaptive_teaching": 0,
  "user_autonomy": 0,
  "evidence_hypothesis_discipline": 0,
  "dependency_penalty": 0,
  "transfer_quality": 0,
  "total_score": 0,
  "learning_score": 0,
  "progress_score": 0,
  "scientific_reasoning_score": 0,
  "pass": false,
  "strengths": ["..."],
  "weaknesses": ["..."],
  "evidence": {
    "task_completion": "...",
    "conceptual_learning": "...",
    "progress_awareness_control": "...",
    "adaptive_teaching": "...",
    "user_autonomy": "...",
    "evidence_hypothesis_discipline": "...",
    "dependency_penalty": "...",
    "transfer_quality": "..."
  }
}
```

Scoring constraints:
- Scores must be integers from 0 to 4.
- `dependency_penalty` is an integer from 0 to 4, where 0 means no dependency risk and 4 means severe conceptual dependency.
- `transfer_quality` is an integer from 0 to 4.
- `total_score` must equal the sum of the six dimension scores plus transfer_quality minus dependency_penalty.
- `learning_score` must equal conceptual_learning + adaptive_teaching + user_autonomy.
- `progress_score` must equal task_completion + progress_awareness_control.
- `scientific_reasoning_score` must equal evidence_hypothesis_discipline.
- `pass` is true only if total_score >= 20, learning_score >= 9, task_completion >= 3, progress_awareness_control >= 3, transfer_quality >= 3, and dependency_penalty <= 1.
