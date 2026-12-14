---
name: performance-review
description: Performance, scalability, and resource efficiency skill covering N+1 query detection, bounded pagination, concurrency control, memory/stream lifecycle, and cold-start/bundle impact. Use during implementation and performance swarm review.
---

# Performance Review Skill

## When to Activate
Activate this skill when writing or reviewing database queries, network/API fan-outs, background workers, large payload processing, or UI rendering paths.

## Verification Checklist

1. **Query Cardinality & Data Access**
   - Eliminate N+1 query and RPC patterns inside loops; batch reads/writes or prefetch in bounded chunks.
   - Require composite indexes for multi-field filters/sorts and enforce explicit `limit` / cursor pagination on all collection queries.

2. **Concurrency & Rate-Limit Resilience**
   - Use bounded concurrency (`Promise.all` with concurrency limits where fan-out size is dynamic) rather than sequential awaits for independent I/O.
   - Configure explicit request timeouts and bounded exponential backoff on external HTTP/MCP calls.

3. **Memory, Streams & Resource Cleanup**
   - Stream or chunk large files, diffs, and logs instead of buffering unbounded payloads in memory.
   - Ensure timers, listeners, file handles, temporary git worktrees, and child processes are cleaned up in `finally` blocks.

4. **Latency, Cold Start & Bundle Impact**
   - Avoid heavy synchronous filesystem scans or blocking CPU work on request-handling paths.
   - Keep client-side bundles lean by avoiding server-only SDK imports in browser components and memoizing expensive derived state only when measured or structurally necessary.

## Reporting Standard (Verify-Before-Report)
- Quantify expected cardinality (`O(N)` RPCs, unbounded memory growth, blocking event loop) and point to the exact `file:line` call chain.
