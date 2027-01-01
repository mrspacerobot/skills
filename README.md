# Skills

Reusable instructions I use with Claude, in the open [Agent Skills](https://agentskills.io) format: one folder per skill, each with a `SKILL.md` and any files it needs.

<!-- skills:start -->
| Skill | What it does |
| --- | --- |
| [`ereader-research-book`](skills/ereader-research-book) | Research a topic and build an offline e-reader book (e-ink EPUB, colour EPUB, PDF) that explains the main sources with worked examples, diagrams and tested code. |
| [`review-code`](skills/review-code) | Review a diff, branch or pull request the way the owner does, and answer the owner's review comments. Use when asked for a code review, before opening a pull request, or when addressing review comments. |
| [`start-project`](skills/start-project) | Set up a new or nearly empty repository with the shared coding and review skills, an AGENTS.md, a pull request template and CI for its language. Use when starting a project or when asked to bring an existing one up to this standard. |
| [`write-code`](skills/write-code) | How code, tests, commits and pull requests should be written. Use before writing or changing code, and when briefing another agent to do so. |
<!-- skills:end -->

## Using a skill

- **Claude (web, desktop, mobile):** zip the skill's folder so the folder itself is the top level of the ZIP (or download `skill-zips` from the latest Actions run), then upload it under Customize > Skills.
- **A project (Claude Code and Codex):** run this in the project, then commit the files it adds. Agents in the cloud only see committed files.

  ```bash
  npx skills add mrspacerobot/skills --skill write-code --skill review-code -a claude-code -a codex
  ```

  `npx skills update` fetches newer versions later; nothing changes by itself.
- **A new project:** start it with the `start-project` skill, without installing it first:

  ```bash
  npx skills use mrspacerobot/skills@start-project --agent claude-code
  ```

- **Claude Code, for every project on one computer:** link the folder into your personal skills directory:

  ```bash
  ln -s "$PWD/skills/ereader-research-book" ~/.claude/skills/ereader-research-book
  ```

## Adding a skill

1. Create `skills/<name>/SKILL.md` with `name` (same as the folder) and a one-sentence `description` in the frontmatter.
2. Put supporting files next to it (`assets/`, `scripts/`) and mention each one in `SKILL.md` where it is used.
3. Push. A GitHub Action rebuilds `skills.json` and the table above; a website can read `skills.json` to list the skills.

## License

MIT
