# CLAUDE.md — sdlc-bootstrap-clone-PjHy14

@AGENTS.md

## Claude Code Specific Wiring

- **Canonical Instructions:** All repository architecture, build/lint/test commands, and coding standards live in `AGENTS.md` above—do not duplicate rules in this file.
- **Portable Skills:** Specialized review and implementation skills live in `.claude/skills/*/SKILL.md`.
- **Deterministic Hooks:** `.claude/settings.json` runs fast `PostToolUse` lint/typecheck checks after file edits (`Edit`, `Write`, `MultiEdit`). Fix any hook failure immediately before proceeding.
- **Headless SDLC Pipeline:**
  - Open Pull Requests against `main` as **Draft** until the Multi-Agent Review Swarm and Post-Review QA Agent pass.
  - Reference the Jira issue key in branch names and PR titles (`feat/<TICKET-KEY>-short-slug`).
