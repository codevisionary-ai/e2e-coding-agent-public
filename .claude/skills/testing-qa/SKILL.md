---
name: testing-qa
description: Testing strategy and QA verification skill covering Given/When/Then acceptance criteria traceability, fast deterministic unit tests vs. post-review integration/E2E separation, and edge-case coverage. Use during coding and QA validation stages.
---

# Testing & QA Skill

## When to Activate
Activate this skill when implementing unit tests during Stage 2 (Coding Agent), reviewing test coverage in Stage 3 (Review Swarm), or executing full integration/API/browser suites in Stage 4 (Post-Review QA Agent).

## Core Principles

1. **Acceptance Criteria Traceability (`Given / When / Then`)**
   - Every **Given / When / Then** acceptance criterion from the approved Jira specification must map to at least one automated test assertion.
   - Cover unhappy paths explicitly: invalid inputs, unauthorized principals, empty states, upstream timeouts, and idempotency/duplicate events.

2. **Strict Separation of Fast vs. Heavy Suites**
   - **Stage 2 Inner Loop (Fast Deterministic Hooks):** Run only fast, hermetic unit tests and typechecks that complete in seconds without external network dependencies.
   - **Stage 4 Post-Review QA:** Execute full integration, database/emulator, API contract, and headless browser/visual E2E suites **only after** static code review passes.

3. **Determinism & Isolation**
   - Never depend on wall-clock sleeps, shared mutable global state, test execution order, or live third-party SaaS endpoints in unit tests.
   - Inject clocks, IDs, and external clients via clean interfaces; use temporary directories/worktrees cleaned up after each test.

4. **QA Evidence Reporting**
   - Record exact commands executed, pass/fail counts, duration, and any visual/DOM assertions verified when posting QA sign-off evidence to the Pull Request.
