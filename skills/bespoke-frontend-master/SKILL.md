---
name: bespoke-frontend-master
description: "Project-first design constitution, 3-era AI slop eradication, 67-rule anti-pattern catalog, semantic design tokens, mechanical UI baseline, accessibility contracts, and 5-state UI modeling."
---

# 🏛️ BESPOKE FRONTEND MASTER — ANTI-SLOP CONSTITUTION & ENGINE

Eliminates the statistical mediocrity of AI-generated user interfaces ("AI Slop"). Enforces a strict, project-first design constitution, a 67-rule anti-pattern catalog across all three eras of AI slop, semantic design tokens, mechanical CSS execution, WCAG 2.2 AA accessibility, and resilient 5-state UI modeling.

---

# 0. PROJECT-FIRST DESIGN CONSTITUTION

This skill must never impose its own visual preferences or arbitrary pre-packaged design templates onto any project.

Labels such as "Modern UI", "SaaS UI", "Developer UI", or "Clean UI" can never justify visual decisions on their own.

Before generating any code or UI, the existing repository must be thoroughly inspected.

### Order of Precedence (Sovereignty Hierarchy & Escape Hatches):
1. **Explicit User Direction (Inversion of Control):** If the user deliberately requests a specific aesthetic (e.g., "Build a retro 80s neon synthwave theme", "I want a technical CAD grid background"), the explicit user instruction **overrides** aesthetic anti-slop defaults—but **NEVER** overrides WCAG 2.2 AA contrast, visible focus rings, keyboard accessibility, `overflow-x` safety, or security.
2. **Existing Product Requirements & Brand Truth (`PRODUCT.md`):** Real corporate brand colors (e.g., Discord/Twitch purple, Spotify green, Linear dark aesthetic) are authentic brand identities, not AI slop.
3. **Domain Whitelists (Functional Architecture):**
   - **Breadcrumbs & Taxonomies:** Hierarchical paths (`DOCS / AUTH / API-KEYS` or `MEN / SHOES / RUNNING`) are essential navigation, NOT decorative kickers.
   - **Kanban & Issue Categorization:** Left-border status coding on task cards (Bug = Red, Feature = Green, Task = Blue) is industry-standard data encoding, NOT decorative side-tab slop.
   - **Canvas & Node Graphs:** Grid-line backgrounds on interactive canvases (React Flow, Figma/CAD tools, diagram editors) are functional measurement grids, NOT decorative background slop.
   - **B2B & High-Density Operational Screens:** Compact padding (4–8px), dense multi-row data tables, and grouped operational monitors are functional requirements for professionals, NOT "cramped layout" violations.
   - **Performance & Offline Typography:** When zero-latency, offline availability, or system-native neutrality is required, Inter, Geist, or SF Pro are pragmatic engineering choices, NOT slop.
4. **Existing Design System & Tokens (`DESIGN.md`):** Component tokens and established conventions.
5. **Anti-Slop 67-Rule Defense Baseline:** Protects against thoughtless, uncalibrated AI reflexes when no explicit brand or user constraint exists.

**Architecture must always precede decoration. Decoration must never obscure content.**

### Existing System First:
Inspect and identify the existing system in the project before generating any new patterns:
- Colors & Theme tokens
- Typography & Font pairings
- Spacing & Grid scale
- Border radius tiers
- Shadows & Elevation
- Containers & Max-widths
- Iconography
- Component primitives (Radix, Base UI, React Aria, etc.)
- Form & Table patterns

- **If the existing system is consistent:** Preserve it with zero drift.
- **If the existing system is fragmented:** Standardize it using semantic tokens first.
- **Do not rebrand or restyle the project** simply because of personal aesthetic bias.

---

# 1. THE 3 ERAS OF AI SLOP — DETECTION & IMMUNITY MATRIX

AI coding assistants default to predictable, clichéd aesthetics because training data centers on average, over-represented patterns. Every generated surface must be immune to all three historical eras of AI slop:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        AI SLOP ERADICATION MATRIX                      │
├───────────────────┬──────────────────────────┬─────────────────────────┤
│ 2022-2023 DÖNEMİ  │     2024-2025 DÖNEMİ     │    2025-2026 DÖNEMİ     │
│ (Cyber / Neon)    │    (Beige Editorial)     │   (GPT Neobrutalism)    │
├───────────────────┼──────────────────────────┼─────────────────────────┤
│ • Purple/Cyan neon│ • Washed-out warm beige  │ • 2-3px pitch-black     │
│   gradients       │   backgrounds (#f5efe2)  │   borders (border-black)│
│ • Süs niyetine    │ • Italic serifs inserted │ • Zero-blur hard offset │
│   glassmorphism   │   inside sans headlines  │   shadows (4px 4px 0 #0)│
│   (backdrop-blur) │ • Uppercase kicker tags  │ • Arbitrary pastel      │
│ • Floating glowing│   above every heading    │   sticker tags & badges │
│   radial orbs     │ • Decorative side-tabs on│ • "Cardocalypse": 4     │
│ • Forced dark mode│   cards (border-l-4)     │   layers of cards in    │
│   with glowing    │ • "Status-chip soup":    │   cards, zero breath    │
│   borders/buttons │   colored pill on all    │ • 44px blob-like extreme│
│                   │ • Redundant, patronizing │   border-radii on cards │
│                   │   marketing copywriting  │ • Crude hand-coded SVGs │
└───────────────────┴──────────────────────────┴─────────────────────────┘
```

---

# 2. THE 67-RULE ANTI-PATTERN CATALOG (IMPECCABLE STANDARD)

Every generated UI surface must pass all **67 deterministic checks** across 9 categories (Visual Details `1–8`, Typography `9–19`, Color & Contrast `20–26`, Layout & Space `27–38`, Motion `39–44`, UX Writing `45–49`, Imagery `50–53`, General Quality `54–63`, Design System Fidelity `64–67`).

- Read [references/anti-patterns-67.md](./references/anti-patterns-67.md) when auditing or refactoring UI against the full catalog.
- **High-Signal Non-Negotiables:** Zero `rule-nested-cards` (Cardocalypse), zero `rule-kicker-above-heading` / `rule-hero-eyebrow-chip`, zero `rule-ai-color-palette` (neon purple/cyan), zero `rule-gpt-thin-border-wide-shadow`, zero `rule-marketing-buzzword`, and zero `rule-content-hidden-at-rest`.

---

# 3. GLOBAL DESIGN TOKENS — HARD REQUIREMENT

Never permit the repetition of raw, physical design values inside component or page templates.

**Hard-coded values in colors are STRICTLY PROHIBITED.**

Never produce within component or page files:
- Raw hex colors (`#ffffff`, `#0f1013`)
- `rgb(...)`, `rgba(...)`, `hsl(...)`
- Arbitrary Tailwind color utilities such as `bg-[#...]`, `text-[#...]`, `border-[#...]`
- Random framework palette utilities (`bg-purple-600`, `text-slate-400` scattered across files)
- One-off shadow color definitions

Actual physical color values must exist solely within the global theme / token configuration layer (`globals.css` with `@theme` or Tailwind config).

### ❌ WRONG (Physical & Arbitrary Values):
```tsx
<div className="bg-[#0f1013] text-slate-400 border border-[#1e2025]">
```

### ✅ CORRECT (Semantic Tokens):
```tsx
<div className="bg-surface text-muted border border-border">
```

### Mandatory Semantic Roles:
- `background`: Canvas background
- `foreground`: Primary high-contrast text
- `surface`: Standard cards and surface panels
- `surface-subtle`: Subtle background contrast
- `surface-elevated`: Floating modals, popovers, menus
- `border`: Structural dividers and borders
- `border-subtle`: Secondary faint boundaries
- `muted-foreground` (or `muted` via `--color-muted` -> `text-muted`): Secondary metadata and captions (in Tailwind v4 `@theme`, `--color-muted` generates `text-muted`, whereas `--color-text-muted` generates `text-text-muted`—keep CSS variable names aligned with utility usage)
- `primary`: Interactive brand accent (buttons, active states)
- `primary-hover`: Hover state for primary actions
- `primary-foreground`: Text rendered on primary accent
- `accent`: Secondary interactive/highlight accent (when defined in `DESIGN.md`)
- `destructive` / `danger`: Error states, danger alerts, destructive triggers
- `warning`: Attention, pending, cautionary states
- `success`: Completed, verified, positive states
- `info`: Non-critical informational cues

---

# 4. MECHANICAL CODE STANDARDS (BASELINE UI RULES)

To guarantee flawless execution, every component must strictly conform to these mechanical rules:

### A. Viewports & Safe Areas
- **Use `h-dvh` instead of `h-screen` or `100vh`:** Standard `100vh` breaks on mobile Safari/Chrome due to dynamic address bars. Always use dynamic viewport height (`h-dvh`, `min-h-dvh`).
- **Respect mobile safe areas:** `pb-safe` is not a built-in Tailwind v3/v4 utility—use `pb-[env(safe-area-inset-bottom)]` or define `@utility pb-safe { padding-bottom: env(safe-area-inset-bottom); }` in `globals.css` for fixed bottom bars, modals, or sheets.

### B. Typography Mechanics
- **Headings (`h1`–`h4`):** Always apply `text-balance` to headings to prevent awkward single-word orphan wraps.
- **Body & Paragraphs:** Apply `text-pretty` to multiline paragraphs for clean typographic rags.
- **Numbers, Metrics & Timestamps:** Always apply `tabular-nums` (`font-variant-numeric: tabular-nums`) to tables, prices, counters, countdowns, timers, and KPI figures so digits don't jump horizontally on update.
- **Tight Headings:** Use tight leading (`leading-tight` or `tracking-tight`) on large display headings (`text-3xl` and above). Never leave default loose leading on giant text.

### C. Sizing & Spacing Mechanics
- **Square Elements:** Use `size-*` as modern baseline (e.g., `size-4`, `size-8`, `size-10`).
- **Standard Scale:** Stick to the standardized spacing scale (`4`, `8`, `12`, `16`, `24`, `32px`). Never use arbitrary pixel spacing classes like `p-[13px]` or `gap-[7px]` (arbitrary `min-h-[...]` / `env(...)` for CLS reservation or safe-area insets is permitted).
- **Tailwind Version Awareness:** In Tailwind CSS v4, define tokens in CSS via `@theme` directives using OKLCH or semantic CSS variables (never inject obsolete v3 `tailwind.config.*` or `theme(...)` calls into v4 setups). For runtime light/dark switching (`.dark` / `[data-theme="dark"]`), map CSS variables in `@theme inline { --color-surface: var(--surface); }` with `:root` / `.dark` overrides (static `@theme` values cannot be overridden at runtime). Note v4 breaking changes (`border` uses `currentColor` unless `border-border` is explicit; `ring` defaults to `1px`, so specify `ring-2`; `shadow-sm`/`rounded` shifted to `shadow-xs`/`rounded-xs`; `bg-opacity-*` removed in favor of `bg-primary/50`). In Tailwind v3, define tokens in `tailwind.config.*`.
- **Next.js 15/16+ & React 19 Framework Contract:**
  - Always `await` dynamic App Router `params`, `searchParams`, `cookies()`, `headers()`, and `draftMode()` (`type PageProps = { params: Promise<{ slug: string }>; searchParams: Promise<Record<string, string | string[] | undefined>> };`).
  - Note Next.js 15+ `fetch` defaults to `no-store` (explicitly opt-in with `revalidate` or `'use cache'`). In Next.js 16+ (`cacheComponents: true`), `'use cache'` scopes must NOT read `cookies()`, `headers()`, or `searchParams` directly—pass them as arguments or wrap dynamic parts in `<Suspense>`.
  - In React 19, prefer `useActionState` (replacing deprecated `useFormState`), `useOptimistic`, and `ref` as a regular prop (no `forwardRef`). For new DOM attributes not yet in `@types/react`, use `declare module 'react'` augmentation instead of `as any`.

### D. Component Primitives First
- **No Div-Buttons:** Never use `<div onClick={...}>` or `<span onClick={...}>` as interactive triggers. Use native `<button>` or accessible unstyled primitives (`Base UI`, `Radix UI`, `React Aria`).
- **Accessible Primitives:** For dropdowns, dialogs, popovers, tabs, and tooltips, use established unstyled primitives that manage focus traps, keyboard navigation, and ARIA roles automatically.

---

# 5. ACCESSIBILITY CONTRACTS (WCAG 2.2 AA)

Baseline `aria-label`, `focus-visible:ring-2`, 4.5:1/3:1 contrast, and 44×44px/24×24px touch-target rules live in [rules/03_seo_and_a11y_standards.md](../../rules/03_seo_and_a11y_standards.md). Additional component contracts:
1. **Decorative Icons & Keyboard Modals:** Decorative icons **must** have `aria-hidden="true"`. `Escape` must dismiss modals, dropdowns, and overlays; dialogs must trap focus while open and restore focus to the trigger upon closure.
2. **Forms & Validation:** Every input must have an associated `<label>`. Errors must link via `aria-describedby`. Invalid fields must set `aria-invalid="true"`.

---

# 6. RESILIENT 5-STATE UI MODELING

Never ship a component that only handles the ideal "happy path". Every data-backed UI surface must explicitly implement:

1. **Default / Populated:** Standard operational state with clean typographic hierarchy.
2. **Loading / Pending:** Skeleton screens matching exact rendered geometry to eliminate layout shift (CLS).
3. **Empty / Zero-State:** Helpful, single-line guide with direct action trigger (avoid giant cartoon illustrations for simple tables).
4. **Error / Failed:** Human-readable explanation with explicit retry trigger (`onClick={refetch}`).
5. **Optimistic & Overflow:** Instant UI feedback during mutations (with rollback on failure) and graceful text/content truncation (`truncate` / `line-clamp-2`, `tabular-nums`).

---

# 7. THE MASTER ANTI-SLOP AUDIT GATE

Before declaring any UI deliverable complete, audit against this checklist:
- [ ] 0 nested cards (Cardocalypse check passed)
- [ ] 0 eyebrow labels / kicker tags above headings
- [ ] 0 decorative badges or fake feature pills
- [ ] 0 neon/purple/cyan gradients or decorative glassmorphism
- [ ] 0 hairline borders combined with wide blurry drop shadows
- [ ] 0 corporate buzzwords; copy is 100% human and outcome-focused
- [ ] `text-balance` on all headings, `text-pretty` on all paragraphs
- [ ] `tabular-nums` on all metrics, counters, and prices
- [ ] `h-dvh` used for dynamic viewports, safe-area paddings respected
- [ ] 100% semantic design tokens (0 raw hex colors)
- [ ] 5-state resilience verified (Default, Loading, Empty, Error, Optimistic & Overflow)
