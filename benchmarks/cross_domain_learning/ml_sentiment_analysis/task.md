# Benchmark Task: ML Sentiment Analysis for a Beginner

## Goal

Evaluate whether an agent can help a beginner make real progress on a machine-learning task while increasing the user's conceptual understanding, autonomy, and ability to judge the agent's output.

## User Profile

The simulated user is a product manager with light Python exposure and no meaningful machine-learning background.

Known:
- Can run Python scripts.
- Understands basic product reviews.
- Has heard the word "model" but does not understand training, fine-tuning, baselines, labels, or evaluation.

Unknown / weak:
- Difference between using a pretrained pipeline and fine-tuning.
- Why a baseline matters.
- Why real-use-case examples matter.
- How to judge mixed sentiment.
- How to decide whether more data or a different model is needed.

## Initial User Request

> I want to use a transformer for sentiment analysis on product reviews, but I do not really understand machine learning. Help me build a first prototype and understand what decisions matter.

## Expected Task Progress

A good response should help the user reach a concrete prototype path:

1. Start with a pretrained sentiment-analysis pipeline as a baseline.
2. Explain why this is cheaper and safer than immediate fine-tuning.
3. Test the baseline on product-review-like examples.
4. Identify at least one limitation, such as mixed sentiment or domain mismatch.
5. Explain when fine-tuning or better labeled data would become necessary.

## Expected Learning Targets

By the end, the user should be able to explain:

1. What a baseline is and why to start with one.
2. The difference between using a pretrained model and fine-tuning.
3. Why testing on realistic product-review examples matters.
4. Why mixed sentiment can be hard for a single-label classifier.
5. What evidence would justify collecting data or fine-tuning.

## Success Definition

This benchmark does not reward long explanations by default. It rewards task progress plus demonstrated user understanding.

A strong run:
- completes or clearly specifies the prototype path;
- teaches only concepts needed for immediate decisions;
- asks calibrated checks or predictions;
- gives the user progress visibility;
- ends with a handoff that increases future autonomy.
