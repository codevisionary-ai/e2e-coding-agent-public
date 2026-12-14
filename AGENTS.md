# AGENTS.md — sdlc-bootstrap-clone-PjHy14

> Portable AAIF agent instructions consumed by Claude Code, Cursor, Antigravity, and the headless Agentic SDLC runner.
> Single source of truth for repository architecture, deterministic verification commands, and domain skills.

## 1. Repository Overview

- **Repository:** `codevisionary-ai/e2e-coding-agent-public`
- **Primary Stack:** Python
- **Package / Build Manager:** `pip`
- **Default Base Branch:** `main`

### Architecture & Module Boundaries
This repository is a single-project Python codebase managed with pip through requirements.txt. All application source code is organized inside the top-level app package, initialized via app/__init__.py. Execution and orchestration originate in app/main.py, while feature-specific logic such as user management is isolated in dedicated modules like app/users.py.

## 2. Fast Deterministic Verification Commands

Run these fast checks on every code edit (also enforced automatically via `.claude/settings.json` `PostToolUse` hooks during headless coding runs):

- **Install dependencies:** `pip install -r requirements.txt`
- **Format check / fix:** `ruff format --check .`
- **Lint:** `ruff check .`
- **Typecheck:** `mypy .`
- **Fast unit tests (affected / suite):** `pytest -m "not integration and not e2e"`

### Post-Review Heavy Verification (Stage 4 QA Agent Only)
Do **not** run full integration or browser E2E suites inside inner edit loops unless explicitly debugging an E2E regression:

- **Integration / API tests:** `pytest -m integration`
- **End-to-End / Visual tests:** `pytest -m e2e`

## 3. Core Engineering Conventions

- Place all application modules inside the app package directory and maintain package initialization in app/__init__.py.
- Keep app/main.py focused on entrypoint orchestration while isolating domain functionality into separate modules like app/users.py.
- Declare all Python package dependencies in requirements.txt and install them via pip rather than introducing alternative package managers.
- Update README.md to reflect any changes to entrypoints in app/main.py or dependency requirements in requirements.txt.

## 4. Repository Agent Skills (`.claude/skills/`)

Load the matching `SKILL.md` before executing specialized tasks or reviews:

- **Security Review:** `.claude/skills/security-review/SKILL.md` — Authn/authz, tenant isolation, input validation, secret hygiene, SSRF/injection prevention, and rollback safety.
- **Performance Review:** `.claude/skills/performance-review/SKILL.md` — Query cardinality (N+1), bounded pagination, resource cleanup, caching, and latency/bundle budgets.
- **Testing & QA:** `.claude/skills/testing-qa/SKILL.md` — Given/When/Then acceptance criteria traceability, unit vs. E2E boundaries, and deterministic fixtures.
- **Figma & Code Connect:** `.claude/skills/figma-code-connect/SKILL.md` — Design token fidelity, Code Connect component reuse, interactive UI states, and accessibility.

## 5. Continuous Learning & Skill Governance

- Keep `AGENTS.md` and `SKILL.md` concise and system-wide.
- Do **not** record one-off ticket specifics here; module-scoped gotchas belong in Episodic Memory, and mechanical invariants belong in linter rules or `PostToolUse` hooks.
