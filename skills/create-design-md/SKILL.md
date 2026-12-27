---
name: create-design-md
description: "Design system architect, dual-context engine (PRODUCT.md + DESIGN.md), and 14 surgical design playbooks (distill, clarify, polish, typeset, harden, critique, etc.)."
---

# 🏛️ DESIGN SYSTEM ARCHITECT & SURGICAL DESIGN ENGINE (`create-design-md`)

Establishes, calibrates, and enforces a repository-level design contract. Prevents AI hallucinations, arbitrary styling, and generic slop through the **Dual-Context Protocol (`PRODUCT.md` + `DESIGN.md`)** and provides **14 surgical design playbooks** (`/distill`, `/clarify`, `/polish`, `/typeset`, `/harden`, etc.) for targeted, non-destructive UI refinement.

---

# 📜 PART 1: THE DUAL-CONTEXT PROTOCOL

AI models revert to statistical slop when they lack durable context. Before generating or refactoring any interface, two binding context files must govern decisions:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        THE DUAL-CONTEXT SHIELD                         │
├───────────────────────────────────┬────────────────────────────────────┤
│          PRODUCT.md               │             DESIGN.md              │
│       (The Human Why)             │        (The Structural How)        │
├───────────────────────────────────┼────────────────────────────────────┤
│ • Product thesis & target user    │ • 60-30-10 semantic token palette  │
│ • Primary task of each view       │ • Modular typography scale         │
│ • Brand archetype & emotional tone│ • Spacing, density & container grid│
│ • Anti-Goals (What it must NEVER  │ • Elevation, radius & shadow tiers │
│   look, sound, or behave like)    │ • Motion budgets & physics easing  │
└───────────────────────────────────┴────────────────────────────────────┘
```

---

## 1. PRODUCT CONTEXT SPECIFICATION (`PRODUCT.md`)

When bootstrapping or formalizing a project, generate or update a root `PRODUCT.md` containing:

```markdown
# Product Context: <Product Name>

## 1. Purpose & Audience
- **Target User:** Who specifically uses this interface (e.g., "Independent café owners during morning rush", "Senior DevOps engineers managing cluster alerts")?
- **Core Problem:** What real-world friction does this tool eliminate?
- **Primary View Action:** What is the single most important action on the main screen?

## 2. Brand Archetype & Tone
- **Archetype:** (e.g., "Dense High-Performance Terminal", "Warm Scandinavian Craft", "Calm Institutional FinTech")
- **Voice:** Direct, human, outcome-focused, zero-pretension.

## 3. Anti-Goals (Strict Prohibitions)
Explicitly list what the product must NEVER look, sound, or feel like:
- ❌ Must NEVER look like a generic crypto/web3 dashboard (zero neon cyan, zero dark glow).
- ❌ Must NEVER use patronizing marketing jargon ("Supercharge", "Next-gen").
- ❌ Must NEVER wrap every single element in nested bordered cards ("Cardocalypse").
- ❌ Must NEVER use playful bouncy cartoon animations.
```

---

## 2. DESIGN SYSTEM SPECIFICATION (`DESIGN.md`)

Generate or update a root `DESIGN.md` conforming to this concrete contract:

### 1. The 60-30-10 Color System
Never pick random palette colors. Distribute visual weight strictly:
- **60% Dominant (Base Surface & Canvas):** Canvas backgrounds, app shells, high-surface panels (`background`, `surface`, `surface-subtle`).
- **30% Secondary (Structure & Typography):** Text hierarchy, borders, separators, secondary containers (`foreground`, `text-muted`, `border`, `surface-elevated`).
- **10% Accent (Interactive Focus):** Primary buttons, active tabs, focus rings, status indicators (`primary`, `primary-hover`, `accent`).

> 📌 **SSOT Cross-Reference:** Full semantic token role definitions (`background`, `surface`, `foreground`, `primary`, `destructive`, etc.), the 67-rule Anti-Slop catalog, and mechanical CSS baseline (`text-balance`, `text-pretty`, `tabular-nums`, `h-dvh`) are governed by `bespoke-frontend-master`. `DESIGN.md` maps those exact semantic roles to concrete OKLCH/hex values and modular scales.

### 2. Typography Hierarchy & Copy Contract
- **Primary & Secondary Typeface:** Body/UI font + optional editorial display or monospace for code/metrics.
- **Type Scale:** Define concrete sizes/leading for Display (`text-4xl`/`5xl`), H1 (`text-2xl`/`3xl`), H2/H3 (`text-lg`/`xl`), Body (`text-sm`/`base`), and Caption (`text-xs`).
- **Anti-Slop Copy Laws:** Zero uppercase kicker/eyebrow tags above headings; plain human outcome-focused language (zero corporate buzzwords).

### 3. Sizing, Spacing & Density Tiers
- **Base Grid:** Standard 4px / 8px scale (`4`, `8`, `12`, `16`, `24`, `32`, `48`, `64px`).
- **Density Profile:**
  - *Compact / Dense:* Developer tools, data tables, monitoring dashboards (padding 6–8px).
  - *Standard:* Typical SaaS, management portals, e-commerce admin (padding 12–16px).
  - *Spacious:* Marketing landing pages, editorial showcases (padding 24–32px).

### 4. Surfaces, Radius & Elevation
- **Border Radius Scale:**
  - `radius-sm` (4px): Subtle control indicators, small inputs.
  - `radius-md` (6–8px): Form inputs, buttons, control triggers.
  - `radius-lg` (8–12px): Standard cards, content panels.
  - `radius-xl` (12–16px): Modals, dialogs, popovers.
  - `radius-full`: True circular buttons and avatar circles.
- **Elevation / Shadows:**
  - `shadow-none`: Flat cards, bordered containers.
  - `shadow-sm`: Subtle hover lifts.
  - `shadow-md`: Dropdown menus, tooltips.
  - `shadow-xl`: Modal overlays, floating drawer panels.
  - **Rule:** Never combine a hairline 1px border with a wide 30px soft shadow simultaneously.

---

# ⚡ PART 2: THE 14 SURGICAL DESIGN PLAYBOOKS

When modifying existing UI, select the exact surgical playbook for the user's intent instead of triggering a blind redesign:

| Playbook | Purpose |
| :--- | :--- |
| `/distill` | Strip clutter, nested cards (`rule-nested-cards`), and visual noise (never strip `/harden` states) |
| `/clarify` | Plain human copywriting; kill corporate buzzwords (`rule-marketing-buzzword`) and vague CTAs |
| `/polish` | Non-destructive spacing (`4/8px`), optical alignment, and border/shadow clash fixes |
| `/typeset` | Modular type scale, `text-balance`, `text-pretty`, `tabular-nums`, zero eyebrows |
| `/bolder` / `/quieter` | Calibrate contrast and visual energy anchored to `DESIGN.md` 60-30-10 tokens |
| `/harden` | Complete 5-state resilience (Loading, Empty, Error, Overflow, `h-dvh`/safe-area) |
| `/colorize` | Map raw hex to semantic OKLCH tokens (`@theme inline` + `:root`/`.dark`) with WCAG AA contrast |
| `/layout` | Break identical 3x3 card grids into Bento, master-detail, or asymmetric rhythm |
| `/animate` / `/delight` | GPU-only (`transform`, `opacity`, `<= 200ms`) micro-interactions and one tactile detail |
| `/critique` / `/audit` | Design Director cognitive-load review (`<= 7` concepts) and WCAG 2.2 AA technical audit |
| `/shape` | Pre-code conceptual framing (primary task, hierarchy, 5 states) before writing JSX |

> 📖 **Full Playbook Steps & 3-Proof UI Refurbishment Protocol (`improve-ui`):** Read [references/playbooks-and-refurbishment.md](./references/playbooks-and-refurbishment.md) before executing a surgical refactor or writing a design plan.

---

## ⚡ Execution Protocol

1. **Zero-Pollution Scope Note:** `PRODUCT.md` and `DESIGN.md` are **intentional project design contracts** (exempt from generic docs clutter bans when the user approves a design system). Store temporary refurbishment plans as Antigravity artifacts or `.gitignore`-d `design-plans/<plan-name>.md`.
2. **If `PRODUCT.md` or `DESIGN.md` does not exist in the project root:**
   - Scan existing styling configurations: inspect Tailwind CSS v4 `@theme` / `@theme inline` in `globals.css` or Tailwind v3 `tailwind.config.*`, CSS root variables, and theme providers.
   - Generate `PRODUCT.md` (user, task, anti-goals) and `DESIGN.md` (60-30-10 tokens including `accent`, typography scale, radius tiers).
3. **If `PRODUCT.md` and `DESIGN.md` exist:**
   - Treat them as the binding visual and copywriting law of the repository; deny any UI change that contradicts either contract.
