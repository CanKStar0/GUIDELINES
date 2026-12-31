---
name: ecommerce-payments-engine
description: "E-commerce and payments engine for integer cent math, Stripe/Iyzico integration, inventory reservation, and order state machines."
---

# 🛒 E-Commerce & Payments Engine — Financial Accuracy & Transaction Resilience

This skill ensures zero floating-point calculation errors in e-commerce workflows, eliminates inventory overselling and race conditions, integrates Stripe and İyzico payment gateways with cryptographic signature verification, and enforces strict order state machines.

---

# HARD BANS — UNFORGIVABLE E-COMMERCE ANTI-PATTERNS

The following practices are **STRICTLY PROHIBITED** across all e-commerce and checkout implementations:

### 1. Trusting Client-Provided Prices or Totals is BANNED
- ❌ **Prohibited:** Allowing the frontend payload to dictate `price`, `discount`, `taxAmount`, or `total` in checkout requests (e.g., `{ productId: "p1", price: 10 }`).
- 💣 **Failure Mode:** Any user can open DevTools and alter the payload, purchasing a $1,000 product for $1.
- ✅ **Mandatory:** The client sends ONLY `productId`, `quantity`, and optional validated voucher codes. All pricing, item sub-totals, discounts, taxes, and final totals must be recalculated exclusively on the server from authoritative database records.

### 2. Floating-Point Financial Arithmetic is BANNED
- ❌ **Prohibited:** Performing currency operations with standard JavaScript numbers (e.g., `itemPrice * 1.18` or `0.1 + 0.2`).
- 💣 **Failure Mode:** Binary precision drift (`$19.990000000000002`) causes discrepancies with payment processors, triggering transaction rejections and reconciliation chaos.
- ✅ **Mandatory:** Perform all financial calculations in integer cents (e.g., `$19.99` is represented as `1999` integer cents) or use `BigInt`.

### 3. Taking Payments Without Inventory Reservation is BANNED
- ❌ **Prohibited:** Charging a customer's card first, and then decrementing inventory stock afterwards.
- 💣 **Failure Mode:** If two users purchase the final unit simultaneously, both are charged, but one cannot be fulfilled (the classic overselling crisis).
- ✅ **Mandatory:** Atomically increment `reserved_stock` before redirecting to payment or generating PaymentIntents. If payment fails or times out within 15 minutes, automatically release the hold via background job.

### 4. Updating Order Status to "PAID" from Client Redirects is BANNED
- ❌ **Prohibited:** Marking an order as "paid" simply because a user landed on `/checkout/success?session_id=...`.
- 💣 **Failure Mode:** Malicious users can navigate directly to the success URL or replay sessions, falsely triggering order fulfillment without ever paying.
- ✅ **Mandatory:** Order status transitions to `paid` must happen **ONLY** inside the cryptographically signed webhook listener (`stripe.webhooks.constructEvent` or İyzico callback verification).

### 5. Storing Raw Card Details in Application Databases is BANNED
- ❌ **Prohibited:** Receiving or persisting raw Primary Account Numbers (PANs), CVVs, or card expiration dates in application payloads or database tables.
- 💣 **Failure Mode:** Direct violation of PCI-DSS compliance, exposing the company to catastrophic liability and severe regulatory penalties.
- ✅ **Mandatory:** Card data must go directly to payment gateway iframes/SDKs (Stripe Elements, İyzico Form). The backend receives only tokenized IDs (`pm_...`, `pi_...`).

---

# ARCHITECTURAL STANDARDS

> 📖 **Code Templates & State Machine:** Read [references/payment-patterns.md](./references/payment-patterns.md) for the integer-cent cart engine, Stripe `constructEventAsync` + `db.transaction()` handler, and `VALID_TRANSITIONS` implementation.

1. **Integer Cent Math:** Represent all prices in integer cents (`unitPriceCents`) and tax rates in basis points (`taxRateBps`); round half-up with `Math.trunc((itemTotal * taxRateBps + 5000) / 10000)`.
2. **Stripe Webhook Verification:** Verify signatures with `stripe.webhooks.constructEventAsync(rawBody, signature, env.STRIPE_WEBHOOK_SECRET)` using `await req.text()` / `arrayBuffer()`. Deduplicate by `event.id` and transition order status inside a single `db.transaction()`.
3. **İyzico 3D Secure & Webhook Verification:**
   - **Signature Verification:** Verify `x-iyz-signature-v3` (HMAC-SHA256 using `env.IYZICO_SECRET_KEY`) before trusting any İyzico callback or webhook payload.
   - **Exact Amount Parity:** Ensure `paidPrice === sum(basketItems.price)` in stringified decimal format (`(cents / 100).toFixed(2)`) and validate `conversationId` + `paymentId` against server-side `pending_payment` order records before transitioning to `paid`.
4. **Strict Order State Machine:** Enforce validated transitions (`draft -> pending_payment -> paid -> processing -> shipped -> delivered -> completed`, with terminal `cancelled`/`refunded` and retryable `failed -> pending_payment`).
5. **Concurrency & Inventory Reservation:**
   - When checkout initiates, increment `reserved_stock` atomically (`SELECT ... FOR UPDATE` or optimistic `version_id`).
   - If payment is not finalized within 15 minutes, a scheduled background cron releases the reservation back to available inventory.
