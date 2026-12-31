---
name: resilient-backend-architect
description: "Defensive and scale-ready backend architect for high-concurrency APIs, distributed rate limiting, idempotency, quota guards, and Zod DTO contracts."
---

# 🏗️ Resilient Backend Architect — Defensive & Scale-Ready Backend Engineering

This skill strictly prohibits naive "happy-path-only" API implementations. It enforces high concurrency safety, cost and quota protection, distributed rate limiting, idempotency, and graceful degradation across all backend services, route handlers, and serverless architectures.

---

# HARD BANS — UNFORGIVABLE BACKEND ANTI-PATTERNS

The following patterns are **STRICTLY PROHIBITED** across all backend and API code:

### 1. In-Memory State in Serverless Runtimes is BANNED
- ❌ **Prohibited:** Storing mutable module-level state (e.g., `let activeUsers = {}`, `let rateLimitCounter = 0`, `let cache = new Map()`) inside Next.js Route Handlers, AWS Lambdas, or Edge functions.
- 💣 **Failure Mode:** Serverless instances spin up and down unpredictably. State is lost on cold starts, counters reset, and rate limiting fails across concurrent instances.
- ✅ **Mandatory:** All persistent and shared state must reside in an external distributed store (Redis / Upstash) or database.

### 2. Naked `SELECT *` & Unbounded Queries are BANNED
- ❌ **Prohibited:** Executing queries without explicit limits (e.g., `SELECT * FROM orders WHERE status = 'pending'`).
- 💣 **Failure Mode:** When a table grows to 50,000+ rows, a single unbounded request consumes gigabytes of RAM, triggers Out-Of-Memory (OOM) crashes, and saturates database I/O.
- ✅ **Mandatory:** Every list endpoint must enforce a strict `LIMIT` (maximum 100) and implement keyset/cursor or offset pagination. Select only needed columns.

### 3. Blind Catch-All Error Swallowing is BANNED
- ❌ **Prohibited:** Writing empty or unclassified try/catch blocks (e.g., `catch (e) { return res.json({ error: "Something went wrong" }) }`).
- 💣 **Failure Mode:** Hides database outages, syntax bugs, and network partition failures. Debugging becomes impossible in production.
- ✅ **Mandatory:** Log structured error details server-side (`console.error` with error type, stack, and context) and return the standardized JSON error envelope defined below (never leak internal infrastructure details; if a project explicitly adopts RFC 9457 `application/problem+json`, apply it uniformly instead of mixing formats).

### 4. Naked Runtime `process.env` Access is BANNED
- ❌ **Prohibited:** Accessing raw environment variables directly throughout business logic (e.g., `const key = process.env.STRIPE_SECRET_KEY`).
- 💣 **Failure Mode:** If an environment variable is missing, undefined, or malformed, the application crashes silently at runtime when a user hits that specific branch.
- ✅ **Mandatory:** Validate all environment variables at startup using a centralized Zod schema (`env.ts` / `@t3-oss/env-nextjs` pattern). Support `skipValidation: !!process.env.SKIP_ENV_VALIDATION` so static builds and CI/CD pipelines do not crash on missing runtime secrets. Fail fast at runtime if variables are invalid.

### 5. Unbounded External Network Requests are BANNED
- ❌ **Prohibited:** Calling external APIs without explicit timeouts (e.g., `await fetch("https://api.openai.com/...")`).
- 💣 **Failure Mode:** If an external vendor experiences high latency, incoming connections accumulate, thread pools exhaust, and the entire server freezes.
- ✅ **Mandatory:** Every outgoing fetch must attach an `AbortSignal.timeout(8000)` (or max 15s for long operations) with dedicated fallback handling.

### 6. Returning HTTP 200 for Failed Operations is BANNED
- ❌ **Prohibited:** Returning status code 200 OK with a body like `{ success: false, error: "Validation failed" }`.
- 💣 **Failure Mode:** API gateways, reverse proxies, uptime checkers, and client caching mechanisms treat failures as healthy responses, corrupting analytics and breaking error boundaries.
- ✅ **Mandatory:** Adhere strictly to semantic HTTP status codes: `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `422 Unprocessable Content`, `429 Too Many Requests`, and `500 Internal Server Error`.

---

# THE 7-LAYER RESILIENCE PIPELINE

Every mutation endpoint and business-critical route must progress through these defense layers:

```
[Incoming Client Request]
            │
            ▼
 1. [Rate Limiter & Bot Guard]  ➔ (Sliding Window via Redis / Upstash)
            │
            ▼
 2. [Strict Zod DTO Validation]➔ (Sanitize Body, Query & URL Params)
            │
            ▼
 3. [Idempotency Key Check]     ➔ (Prevent Duplicate Charges / Mutations)
            │
            ▼
 4. [Quota & Token Budget Guard]➔ (Track API Costs & Tenant Resource Quotas)
            │
            ▼
 5. [Core Business Logic]       ➔ (Clean Architecture, Typed DTOs, Single SSOT)
            │
            ▼
 6. [Resilient Fetch & DB]      ➔ (Timeout AbortController + Circuit Breakers)
            │
            ▼
 7. [Structured JSON Envelope]  ➔ (Standard Error & Success Formats)
```

---

# IMPLEMENTATION STANDARDS & API ENVELOPE

> 📖 **Code Templates & Envelope Specs:** Read [references/implementation-patterns.md](./references/implementation-patterns.md) before writing Route Handlers, Zod DTOs, Redis locks, or quota guards.

1. **Zod DTOs (v3 & v4 Safe):** Inspect `package.json` `zod` version first (`z.strictObject` / `z.uuid()` in Zod v4 vs `z.object().strict()` / `z.string().uuid()` in Zod v3). Always `await` Next.js 15+ `params`, `cookies()`, and `headers()`.
2. **Idempotency & Distributed Locks:** Honor `Idempotency-Key` headers with owner-safe `crypto.randomUUID()` lock tokens and Lua-script release (`@upstash/redis` HTTP SDK primary for serverless/Edge; `ioredis` only on persistent Node servers).
3. **Timeouts:** Use `AbortSignal.timeout(8000)` + `AbortSignal.any(...)` on every outgoing `fetch`.
4. **Atomic Quota Guard:** Check, increment, and set monthly TTL atomically in one Redis Lua script so crashes never leave immortal keys.
5. **Standardized Envelope:** Return `{ success, statusCode, data|error, meta: { timestamp, requestId } }` (or RFC 9547 `application/problem+json` uniformly). Never leak raw SQL, paths, or stack traces.
