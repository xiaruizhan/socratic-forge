# GitHub Publishing Guide

## Recommended Repository

- Name: `socratic-forge`
- Visibility: public when the README and license are ready; private if you want to iterate before announcement.
- Description: `Skills for human-agent co-learning: learn while making progress in unfamiliar domains.`

## Local Setup

```bash
git status
git add .
git commit -m "feat: initialize socratic forge skills"
```

## Create the GitHub Repository

Option A: GitHub website

1. Open https://github.com/new
2. Repository name: `socratic-forge`
3. Choose Public or Private.
4. Do not initialize with README, `.gitignore`, or license because this project already has local files.
5. Create repository.

Option B: GitHub CLI

```bash
gh repo create socratic-forge --public --source=. --remote=origin --push
```

Use `--private` instead of `--public` if you want a private repository.

## Push an Existing Local Repository

If you created the repository on the website:

```bash
git remote add origin https://github.com/<your-username>/socratic-forge.git
git push -u origin main
```

## Before Public Announcement

- Replace the placeholder `LICENSE` with a real open-source license.
- Add one complete benchmark example.
- Add one short demo transcript showing ordinary agent vs Socratic Forge.
- Make sure all published `SKILL.md` files are in English.
