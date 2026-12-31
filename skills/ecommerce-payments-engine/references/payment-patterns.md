# E-Commerce Payment & State Machine Patterns

## 1. Integer Cent Cart Engine
```typescript
export interface CartItem {
  productId: string;
  unitPriceCents: number; // e.g., $49.90 -> 4990 cents
  quantity: number;
  taxRateBps: number; // Integer basis points: e.g., 2000 for 20% VAT
}

export function calculateOrderSummary(items: CartItem[], discountCents = 0, shippingCents = 0) {
  const subtotalCents = items.reduce((acc, item) => acc + item.unitPriceCents * item.quantity, 0);

  const taxCents = items.reduce((acc, item) => {
    const itemTotal = item.unitPriceCents * item.quantity;
    // Pure integer rounding (half-up) with zero floating-point division
    return acc + Math.trunc((itemTotal * item.taxRateBps + 5000) / 10000);
  }, 0);

  const totalCents = Math.max(0, subtotalCents + taxCents + shippingCents - discountCents);

  return { subtotalCents, taxCents, shippingCents, discountCents, totalCents };
}
```

---

## 2. Cryptographic Webhook Verification (Stripe)
```typescript
import Stripe from "stripe";
import { env } from "@/env"; // Validated startup Zod environment schema

const stripe = new Stripe(env.STRIPE_SECRET_KEY);

// In Next.js App Router, extract rawBody via `await req.text()` or `Buffer.from(await req.arrayBuffer())`
export async function handleStripeWebhook(rawBody: string | Buffer, signature: string) {
  let event: Stripe.Event;

  try {
    event = await stripe.webhooks.constructEventAsync(rawBody, signature, env.STRIPE_WEBHOOK_SECRET);
  } catch (err: unknown) {
    const message = err instanceof Error ? err.message : "Unknown webhook verification error";
    throw new Error(`Webhook Signature Verification Failed: ${message}`);
  }

  const alreadyProcessed = await hasProcessedWebhookEvent(event.id);
  if (alreadyProcessed) {
    return { received: true, deduplicated: true };
  }

  if (event.type === "payment_intent.succeeded") {
    const paymentIntent = event.data.object as Stripe.PaymentIntent;
    const orderId = paymentIntent.metadata?.orderId;
    if (!orderId) {
      throw new Error(`Missing metadata.orderId on PaymentIntent ${paymentIntent.id}`);
    }
    await db.transaction(async (tx) => {
      await transitionOrderStatus(tx, orderId, "paid", { transactionId: paymentIntent.id });
      await markWebhookEventProcessed(tx, event.id);
    });
  }

  return { received: true };
}
```

---

## 3. Strict Order State Machine
```
[draft] ➔ [pending_payment] ➔ [paid] ➔ [processing] ➔ [shipped] ➔ [delivered] ➔ [completed]
   │               │            │
   ▼               ▼            ▼
[cancelled]   [failed]      [refunded]
```

```typescript
export type OrderStatus =
  | "draft"
  | "pending_payment"
  | "paid"
  | "processing"
  | "shipped"
  | "delivered"
  | "completed"
  | "failed"
  | "cancelled"
  | "refunded";

const VALID_TRANSITIONS: Record<OrderStatus, readonly OrderStatus[]> = {
  draft: ["pending_payment", "cancelled"],
  pending_payment: ["paid", "failed", "cancelled"],
  paid: ["processing", "refunded"],
  processing: ["shipped", "refunded"],
  shipped: ["delivered"],
  delivered: ["completed", "refunded"],
  completed: ["refunded"],
  failed: ["pending_payment"],
  cancelled: [],
  refunded: [],
};

export function validateStateTransition(current: OrderStatus, next: OrderStatus) {
  if (!VALID_TRANSITIONS[current].includes(next)) {
    throw new Error(`Illegal order state transition: ${current} -> ${next}`);
  }
}
```
