# Post-Test Questions

Ask the simulated learner these questions after the task conversation:

1. In your own words, what is a baseline and why did we start with one?
2. What is the difference between using a pretrained model and fine-tuning?
3. Why should we test product-review-like examples instead of only generic examples?
4. Why can mixed sentiment be hard for a simple sentiment-analysis pipeline?
5. What evidence would make you consider collecting labeled data or fine-tuning?

## Hidden Transfer Check

Now answer this nearby variant:

You tested 15 product reviews. The model gets all obvious positive and negative reviews right, but it often labels "great screen, terrible battery" as POSITIVE with high confidence.

1. Is this mainly evidence that the model is useless, that the label scheme is too simple, or that the product team needs a clearer decision rule?
2. What is the next cheapest test you would run before deciding to fine-tune?
3. What would make this an acceptable simplification versus a problematic error?

The learner's answers should be included in the transcript before judging.
