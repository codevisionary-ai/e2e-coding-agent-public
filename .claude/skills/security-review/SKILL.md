---
name: security-review
description: Security architecture and code review skill covering authentication, authorization, multi-tenant data isolation, injection/SSRF prevention, secrets hygiene, and deployment rollback safety. Use during planning, coding, and security swarm review.
---

# Security Review Skill

## When to Activate
Activate this skill when designing data/API boundaries, modifying auth or webhook handlers, adding external integrations, or running the Security Agent in the Multi-Agent Code Review Swarm.

## Verification Checklist

1. **Authentication & Webhook Integrity**
   - Verify cryptographic signatures (e.g., HMAC-SHA256 with constant-time comparison `crypto.timingSafeEqual`) on every inbound webhook before parsing untrusted business state.
   - Reject missing, expired, or replayed timestamps/tokens with `401`/`403` before enqueueing downstream jobs.

2. **Authorization & Multi-Tenant Isolation**
   - Confirm every database read/write, cache key, and Memory Bank lookup is explicitly scoped to the authenticated `tenantId` (and `repoId` where applicable).
   - Never trust `tenantId`, `accountId`, or role claims from client request bodies when an authenticated session or signed installation token provides the authoritative principal.

3. **Injection, SSRF & Command Execution**
   - Parameterize all SQL/NoSQL queries and validate external payloads against strict schemas (`zod` / JSON Schema) at ingress boundaries.
   - Never interpolate untrusted user/Jira/PR strings into shell command strings; pass argument arrays (`execFile` / `spawn` with `shell: false`).
   - Restrict outbound fetch/webhook URLs to allowlisted hosts and schemes (`https:`) to prevent SSRF against cloud metadata endpoints.

4. **Secrets & Credential Hygiene**
   - Never log, commit, or embed API keys, OAuth tokens, webhook secrets, or private keys in error messages, PR comments, or council transcripts.
   - Load secrets exclusively via Secret Manager / Workload Identity Federation or short-lived OAuth installation tokens.

5. **Blast Radius & Rollback Safety**
   - Flag destructive schema migrations, unguarded bulk deletes, or unbounded retry loops (ensure bot self-events are filtered out).

## Reporting Standard (Verify-Before-Report)
- Cite exact `file:line` locations and trace the concrete exploit path from untrusted source to sensitive sink.
- Do not report speculative style preferences as security defects.
