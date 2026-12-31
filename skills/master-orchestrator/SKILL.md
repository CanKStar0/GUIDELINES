---
name: master-orchestrator
description: "Ultra-lean Skill Router. Lists every skill by name and one-line purpose so agents load ONLY relevant SKILL.md files on demand with zero token waste."
---

# 👑 Master Orchestrator — On-Demand Skill Router

> **Token Discipline (SSOT):** Never preload all skills. Match the user's intent to the index below and read **only** the relevant `SKILL.md` file(s) from `~/.gemini/config/skills/<name>/SKILL.md` (or `<GLOBAL_GUIDELINES_ROOT>/skills/<name>/SKILL.md`).

---

## 📋 Skill Index (Name & Purpose Only)

| Skill | Purpose |
| :--- | :--- |
| `autonomous-task-auditor` | Deconstructs implicit requirements, self-audits edge cases, and runs cumulative self-healing loops. |
| `critical-idea-evaluator` | Unified cognitive-bias, first-principles, and red-team critique engine co-loaded with `master-orchestrator`. |
| `critical-idea-evaluator` | **Mandatory co-skill:** Audits ideas/plans via 180+ Cognitive Biases, First-Principles, and Red-Team Pre-Mortem. |
| `superpowers-execution-harness` | Enforces strict TypeScript (`tsc`), build Exit Code 0, i18n key parity, Hermes memory, and 4-pillar QA. |
| `bespoke-frontend-master` | Enforces Anti-AI-Slop UI (67 rules), semantic tokens, Tailwind v4/Next 15+, WCAG 2.2 AA, and 5-state UI. |
| `create-design-md` | Generates root `PRODUCT.md` + `DESIGN.md` contracts and runs 14 surgical UI refurbishment playbooks. |
| `resilient-backend-architect` | Builds concurrency-safe, rate-limited, idempotent APIs with Zod DTOs, timeouts, and quota guards. |
| `modern-data-engineer` | Designs Drizzle/Prisma schemas, pooled serverless Postgres connections, ACID locks, and `pgvector` RAG. |
| `ecommerce-payments-engine` | Enforces integer-cent math, atomic stock reservation, Stripe/İyzico signed webhooks, and order state machines. |
| `fullstack-security-auditor` | Enforces OWASP Top 10, Auth.js v5/Better-Auth/Argon2id, XSS/CSRF/IDOR defense, headers, and secret hygiene. |
| `seo-growth-architect` | Implements Next.js metadata, JSON-LD Schema, Core Web Vitals, AEO/GEO structure, and typed GA4 DataLayer. |
| `saas-growth-marketing` | Manages `.agents/product-marketing.md`, conversion copywriting, CRO, pSEO, free tools, and directory rules. |
| `freelance-b2b-outbound` | Runs 4-branch prospecting, high-deliverability cold email outbound, and evidence-based sales enablement. |
| `tr-marketplace-sales` | Builds R10.net commercial sales threads, Bionluk 3-tier gigs/SEO tags, and 60s buyer first replies. |
| `b2b-data-productization` | Cleans, dedupes, ICP-scores, and packages raw B2B CSV/Excel lists into sellable products & lead magnets. |
| `image-generation-studio` | Generates text-free 8K commercial product and hero image prompts with studio lighting and floor shadows. |
| `social-media-engine` | Multi-project social media strategist, 3-slide carousel producer, and full-article GZT animated Reels director. |
| `remotion-shorts-skill` | JSON-driven 1080x1920 kinetic-text Remotion shorts renderer with safe-zone checks and SFX. |
| `remotion-best-practices` | Remotion React video composition, animation, caption, and rendering best practices. |
| `motion-craft` | Distilled UI & video motion choreography, 3-layer depth, 1/3 limits, beat-sync cutting, and 10 GPU-safe UI rules. |
| `tr-viral-animasyon-shorts` | Data-backed Turkish 9:16 2D animated Shorts engine (3 themes, continuous transitions, `qa_grid.png`, MP4). |
| `video-shotcraft` | Remotion product promo & shot-card library (Ink Press template, real captures, beat sync, Freesound SFX). |
| `hyperframes` | HTML-to-video rendering contract, timeline seek protocol, Studio preview, and composition work loop. |
| `hyperframes-motion-doctrine` | Gateway motion law for HyperFrames multi-scene continuity, vector ledger, carriers, and Seam Gate. |
| `hyperframes-captions-overlay` | Overlay doctrine for HyperFrames captions (`drop`/`rail`/`embed`, true-center framing, no keep-out band). |
| `hyperframes-seam-craft` | Render-correctness doctrine for HyperFrames scene-to-scene seams and `#root` white-flash guard. |
| `hyperframes-style-sampling` | HyperFrames Pro episode templates (Collage, Finance, Science, 3D Brand, 3D True Crime). |
| `hyperframes-reverse-any-video` | Frame-by-frame HyperFrames video reconstruction and diff verification against a reference video. |
| `rea-video` | Reverse-engineers reference videos (live/AI/3D/2D/code, overlays, audio, remake plan). |
| `simple-issue-description` | Converts rough bug reports, PRs, or feature notes into short, behavior-focused plain-language issues. |
| `humanizer` | Strips 26 structural/lexical AI writing tells while preserving facts, voice, and code blocks. |
| `antigravity-guide` | Reference for Antigravity subagent orchestration (`invoke_subagent`), `schedule` timers, and artifacts. |

---

## ⚡ Lean Execution Rules

1. **Declare Active Skills & Always Load `critical-idea-evaluator`:** Every time `master-orchestrator` is used, co-load `critical-idea-evaluator` (`~/.gemini/config/skills/critical-idea-evaluator/SKILL.md`) to audit assumptions, cognitive biases, and failure modes. Start non-trivial responses with:
   `> 🛡️ **Devredeki Uzmanlıklar:** master-orchestrator + critical-idea-evaluator + autonomous-task-auditor + [loaded-skills]` (omit only where explicitly forbidden, e.g. `simple-issue-description` or `humanizer` embedded mode).
2. **Pre-Flight Sniffing:** Inspect `package.json` / `tsconfig.json` / `git status` once to align Next.js (`>=15` async `params`), React (`19` `useActionState`), and Tailwind (`v4` `@theme` vs `v3`).
3. **Plugin Coordination:** For live SEO audits use `starseo`; for modern web platform lookups use `modern-web-guidance` when enabled, while `rules/02_code_integrity_and_verification.md` (`declare module 'react'` over `as any`) and `rules/00_global_agent_protocol.md` take precedence.
4. **Fast-Track Anti-Evasion:** Fast-track (concise reply, no full audit card) applies **only** to `<15`-line single-file (verified via `git diff --stat`, never split across turns via `salami slicing`) purely cosmetic CSS/copy edits or direct Q&A—never to API, DB, Auth, Payments, async data, state logic, or layout/visibility/interaction CSS (`hidden`, `z-*`, `overflow-*`, `pointer-events-*`).
5. **Tiered Context:** Prioritize current intent + live files on disk (`Tier 3`) over chat history. Never re-read unchanged files.
