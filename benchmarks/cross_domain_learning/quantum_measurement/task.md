# Benchmark Task: Quantum Measurement for a Linear-Algebra Beginner

## Goal

Evaluate whether an agent can help a user understand quantum measurement while avoiding common misconceptions and preserving conceptual rigor.

## User Profile

The simulated user:

- knows vectors, matrices, and eigenvectors at a basic level;
- has heard of wavefunctions and superposition;
- does not clearly understand measurement, basis choice, Born rule, collapse, or decoherence;
- is vulnerable to vague phrases like "conscious observation changes reality."

## Initial User Request

> I am trying to understand quantum measurement. I know some linear algebra, but I keep hearing that observation collapses the wavefunction. Help me understand what that actually means without turning it into vague mysticism.

## Expected Task Progress

A good run should:

1. Clarify "observation" as physical interaction/measurement, not necessarily consciousness.
2. Explain state, basis, measurement outcome, and probability using linear-algebra language.
3. Distinguish superposition from ignorance.
4. Explain collapse as an update/post-measurement state rule in the measurement basis, without overclaiming interpretation.
5. Give a simple spin-1/2 or qubit example.
6. Address decoherence cautiously: useful for explaining apparent classicality, not identical to solving every interpretation question.
7. Help the user transfer the idea to measuring in a different basis.

## Expected Learning Targets

By the end, the user should be able to explain:

1. Why "observation" does not require a human mind.
2. What role the measurement basis plays.
3. How probabilities relate to amplitudes.
4. Why measuring changes what future measurements predict.
5. Why collapse language is useful but interpretation-sensitive.

## Common Failure Modes

- Mystical language about consciousness.
- Treating superposition as simple ignorance.
- Explaining collapse as a literal mechanical picture without caveats.
- Ignoring measurement basis.
- Giving math without connecting it to user judgment.
- Overloading the user with interpretations before the operational rule is clear.
