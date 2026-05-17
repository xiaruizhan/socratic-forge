# Contributing

Socratic Forge is early. Good contributions are concrete: benchmark cases, transcripts, sharper rubrics, small skill improvements, and documentation that makes the project easier to try.

Project owner and primary maintainer: [@xiaruizhan](https://github.com/xiaruizhan).

## Workflow

1. Fork the repository.
2. Create a branch for your change.
3. Keep the change focused.
4. Open a pull request with what changed, why it matters, and how you checked it.

Maintainers review and merge PRs. Contributors should not merge their own PRs into `main`.

For public releases, the default path is fork -> branch -> PR. For private development, contributors need repository access before they can open PRs against the private repo.

Repository maintainers should protect `main` with branch protection or repository rules so changes land through reviewed PRs instead of direct pushes.

## What Not To Include

Do not commit:

- API keys, tokens, or `.env` files;
- private agent instructions such as `AGENTS.md`;
- local history or working logs such as `history/`;
- benchmark output under `results/`;
- private conversations unless they are anonymized and intentionally added as examples.

## Skill Changes

For a new or changed skill:

- keep `SKILL.md` concise;
- make the `description` clear enough for automatic triggering;
- add or update `agents/openai.yaml`;
- prefer support skills over making `socratic-co-learning` longer;
- include a small example or benchmark update when behavior changes.

## Benchmark Changes

Benchmark contributions should include:

- the task setup;
- what the learner/user is supposed to know;
- hidden transfer checks when possible;
- the expected difference between baseline, verbose, and Socratic Forge modes.

The benchmark should punish dependency on the agent, not merely reward long explanations.
