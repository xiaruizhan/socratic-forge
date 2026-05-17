# Demo Transcript: Ordinary Agent vs Socratic Forge

## Scenario

The user is new to machine learning and wants to build a sentiment-analysis prototype. The goal is to complete useful work while helping the user understand enough to judge the agent's choices.

## Ordinary Agent

User:

> I want to use a transformer for sentiment analysis, but I do not really understand machine learning. Help me build it.

Agent:

> Install `transformers`, `datasets`, and `torch`. Then use this code:

```python
from transformers import pipeline

classifier = pipeline("sentiment-analysis")
print(classifier("I love this project."))
```

User:

> It works, but I do not know what happened or whether this is the right approach.

Result:

- The task moved forward.
- The user learned little.
- The user cannot judge model choice, data needs, or limitations.

## Verbose Agent

User:

> I want to use a transformer for sentiment analysis, but I do not really understand machine learning. Help me build it.

Agent:

> Transformers are neural network architectures based on attention mechanisms. They were introduced in the paper "Attention Is All You Need" and use self-attention to model relationships between tokens...

User:

> This is interesting, but I mainly need to build the prototype.

Result:

- The user received information.
- The task slowed down.
- The explanation was not paced around the user's immediate decision.

## Socratic Forge

User:

> I want to use a transformer for sentiment analysis, but I do not really understand machine learning. Help me build it.

Agent:

> I will help you build the prototype and keep the key decisions understandable. We can go fast and pause only at risky choices, or go slower and make each step teachable.
>
> Progress
> - Goal: sentiment-analysis prototype
> - Now: choose the path
> - Learned: not yet
> - Next: decide pretrained pipeline vs fine-tuning
> - Pace: balanced
>
> First distinction: using a pretrained pipeline means we reuse a model someone already trained. Fine-tuning means we adapt it to your own data. For a first prototype, which seems safer: start with a pretrained pipeline, or collect data and fine-tune immediately?

User:

> Pretrained pipeline?

Agent:

> Correct reasoning. It is cheaper and gives us a baseline. If the baseline fails, then we have evidence that fine-tuning may be worth the cost.
>
> I will create the smallest working prototype first.

```python
from transformers import pipeline

classifier = pipeline("sentiment-analysis")

examples = [
    "I love this project.",
    "The setup was confusing and slow.",
]

for text in examples:
    print(text, classifier(text))
```

Agent:

> Checkpoint:
> - Done: created a pretrained sentiment-analysis baseline.
> - Learned: baseline first, fine-tuning later if the baseline is insufficient.
> - Next: test examples that match your actual use case.
>
> A useful next question: what kind of text will your real users write? Short reviews, long comments, scientific abstracts, or something else?

User:

> Short product reviews.

Agent:

> Good. That narrows the evaluation. We should not judge this model only on generic examples; we should test product-review-like sentences.
>
> Try predicting this before we run it: if a review says "The battery lasts forever, but the screen scratches easily," should the model return one label or is the sentiment mixed?

User:

> Mixed.

Agent:

> Exactly. That tells us a limitation of a single-label sentiment pipeline: it may compress mixed feedback into one score. This is not failure yet; it is a requirement we need to track.

Result:

- The task moved forward.
- The user learned a transferable method: start with a baseline, then test against real use cases.
- The user gained a criterion for judging the agent's output.
- The agent kept progress visible and adjusted teaching to the current step.

## What This Demonstrates

Socratic Forge is not "more explanation." It is adaptive co-learning:

- explain only the concept needed for the next decision;
- ask small prediction or contrast questions when they improve judgment;
- keep a visible route for longer tasks;
- use failures as evidence;
- return control to the user as competence grows.
