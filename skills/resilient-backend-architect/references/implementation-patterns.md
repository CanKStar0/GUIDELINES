# Resilient Backend Implementation Patterns & Envelopes

## 1. Strict Runtime Validation & DTOs via Zod (v3 & v4 Safe)
Check `package.json` for `zod` version first:
- **Zod v4 (`^4.0.0`):** `z.strictObject({ ... })` and `z.uuid()`.
- **Zod v3 (`^3.0.0`):** `z.object({ ... }).strict()` and `z.string().uuid()`.

In Next.js 15+ Route Handlers, always `await` dynamic `params`, `cookies()`, and `headers()` before reading (`const { id } = await params;`).

```typescript
import { z } from "zod";

// Zod v4 shown; for Zod v3 use z.object({...}).strict() and z.string().uuid()
export const CreateOrderSchema = z.strictObject({
  productId: z.string().min(10).max(64),
  quantity: z.number().int().min(1).max(100),
  currency: z.enum(["USD", "EUR", "TRY"]),
  shippingAddress: z.strictObject({
    street: z.string().min(5).max(200),
    city: z.string().min(2).max(50),
    postalCode: z.string().regex(/^\d{5}$/, "Invalid postal code"),
  }),
});

export type CreateOrderDTO = z.infer<typeof CreateOrderSchema>;
```

---

## 2. Idempotency & Distributed Locking (Serverless HTTP Redis Primary)
Use `@upstash/redis` (HTTP) in serverless/Edge runtimes to avoid TCP connection exhaustion (use `ioredis` only in long-lived Node servers).

```typescript
const RELEASE_LOCK_LUA = `
  if redis.call("get", KEYS[1]) == ARGV[1] then
    return redis.call("del", KEYS[1])
  else
    return 0
  end
`;

export async function handleIdempotentMutation<T>(key: string, fn: () => Promise<T>): Promise<T> {
  const cachedResponse = await redis.get<string>(`idempotency:${key}`);
  if (cachedResponse) {
    return (typeof cachedResponse === "string" ? JSON.parse(cachedResponse) : cachedResponse) as T;
  }

  const lockToken = crypto.randomUUID();
  // @upstash/redis HTTP syntax (for ioredis: redis.set(key, lockToken, "EX", 30, "NX"))
  const acquiredLock = await redis.set(`idempotency:lock:${key}`, lockToken, { ex: 30, nx: true });
  if (!acquiredLock) {
    throw new ConflictError("Concurrent operation in progress for this idempotency key.");
  }

  try {
    const result = await fn();
    await redis.set(`idempotency:${key}`, JSON.stringify(result), { ex: 86400 });
    return result;
  } finally {
    await redis.eval(RELEASE_LOCK_LUA, [`idempotency:lock:${key}`], [lockToken]);
  }
}
```

---

## 3. Network Timeouts via Modern `AbortSignal`
```typescript
export async function fetchWithTimeout(url: string, options: RequestInit = {}, timeoutMs = 8000) {
  try {
    const timeoutSignal = AbortSignal.timeout(timeoutMs);
    const signal = options.signal ? AbortSignal.any([options.signal, timeoutSignal]) : timeoutSignal;
    return await fetch(url, { ...options, signal });
  } catch (err: unknown) {
    if ((err instanceof DOMException || err instanceof Error) && (err.name === "TimeoutError" || err.name === "AbortError")) {
      throw new Error(`External service timed out or aborted (${timeoutMs}ms limit).`);
    }
    throw err;
  }
}
```

---

## 4. Atomic Quota & Token Budget Guard
```typescript
const RESERVE_BUDGET_LUA = `
  local current = redis.call("incrby", KEYS[1], tonumber(ARGV[1]))
  if redis.call("ttl", KEYS[1]) < 0 then
    redis.call("expire", KEYS[1], tonumber(ARGV[2]))
  end
  if current > tonumber(ARGV[3]) then
    redis.call("decrby", KEYS[1], tonumber(ARGV[1]))
    return -1
  end
  return current
`;

export async function enforceTokenBudget(orgId: string, estimatedTokens: number) {
  const usageKey = `usage:${orgId}:${currentMonth()}`;
  const monthlyLimit = await getOrgMonthlyTokenLimit(orgId);
  const ttlSeconds = 60 * 60 * 24 * 35;
  // @upstash/redis syntax (for ioredis: redis.eval(SCRIPT, 1, usageKey, ...))
  const result = Number(await redis.eval(RESERVE_BUDGET_LUA, [usageKey], [estimatedTokens, ttlSeconds, monthlyLimit]));

  if (result < 0) {
    throw new QuotaExceededError("Monthly token budget exhausted. Please upgrade your plan.");
  }
}
```

---

## 5. Standardized API Envelope & Error Format

### Success Response (200 / 201):
```json
{
  "success": true,
  "statusCode": 200,
  "data": { "orderId": "ord_98a7b6c5", "status": "processing" },
  "meta": { "timestamp": "2026-10-11T12:00:00Z", "requestId": "req_xyz123" }
}
```

### Standard Error Response (4xx / 5xx):
```json
{
  "success": false,
  "statusCode": 422,
  "error": {
    "code": "VALIDATION_FAILED",
    "message": "Payload validation failed.",
    "details": [{ "field": "quantity", "issue": "Quantity cannot exceed 100." }]
  },
  "meta": { "timestamp": "2026-10-11T12:00:00Z", "requestId": "req_xyz123" }
}
```
*Never leak raw SQL queries, file system paths, or internal server stack traces to clients.*
