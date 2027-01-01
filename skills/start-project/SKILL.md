---
name: start-project
description: Set up a new or nearly empty repository with the shared coding and review skills, an AGENTS.md, a pull request template and CI for its language. Use when starting a project or when asked to bring an existing one up to this standard.
---

# Starting a project

Everything an agent needs is committed to the repository, because agents in the cloud see nothing else.

Never overwrite a file that exists. Show what would change and ask.

## 1. Find out

Read the repository first. Ask only for what it does not answer: what the project is for, its language, and where it runs.

## 2. Install the shared skills

```bash
npx skills add mrspacerobot/skills --skill write-code --skill review-code -a claude-code -a codex -y
```

This adds `.agents/skills/`, links in `.claude/skills/`, and `skills-lock.json`. Commit all three, and do not edit the installed copies: a change belongs in the skills repository.

## 3. Write AGENTS.md

Start from [assets/AGENTS.md](assets/AGENTS.md) and fill in every `<...>`. Keep it to what is true for this project only, and leave out what the skills already say. Claude Code and Codex both read this file. Do not add a `CLAUDE.md`, because Claude Code would then read that instead.

List only commands you have run. If there is no code yet, set up the language's standard project first.

## 4. Add the pull request template

Copy [assets/pull_request_template.md](assets/pull_request_template.md) to `.github/pull_request_template.md`. Drop the screenshots section if the project has no interface.

## 5. Add CI

Write `.github/workflows/ci.yml` for the project's language. For Rust, start from [assets/ci-rust.yml](assets/ci-rust.yml). For another language, keep its structure and replace the steps.

- Run the same commands as AGENTS.md: formatting, linter with warnings as errors, tests.
- Run on every pull request and on pushes to `main`.
- Give the job read access only and a time limit.
- Pin actions to a full commit ID with the version in a comment. Look up the current release; do not copy an old one.
- Take tool versions from the repository, not from the workflow.

## 6. Hand over

Run every command in AGENTS.md. Then open one pull request and report the results, including what was not run. CI must have passed on it at least once.
