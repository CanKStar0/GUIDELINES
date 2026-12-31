# 🧠 GUIDELINES: Universal AI Agent Constitution & Skill Hub

<p align="center">
  <img src="https://img.shields.io/badge/Antigravity-Supported-4285F4?logo=google&logoColor=white" alt="Antigravity" />
  <img src="https://img.shields.io/badge/Cursor-Compatible-000000?logo=cursor&logoColor=white" alt="Cursor" />
  <img src="https://img.shields.io/badge/Claude_Code-Ready-D97706?logo=anthropic&logoColor=white" alt="Claude Code" />
  <img src="https://img.shields.io/badge/OpenAI_Codex-Compliant-10A37F?logo=openai&logoColor=white" alt="Codex" />
  <img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License MIT" />
</p>

> **Single Source of Truth (SSOT), Cross-Platform, and Tool-Agnostic AI Agent Constitution & Skill Library.**
>
> Equip any coding assistant (**Cursor, Claude Code, Antigravity, GitHub Copilot, OpenAI Codex**) with a battle-tested Principal Software Architect persona and specialized on-demand skills—**with zero project-level configuration bloat**.

---

## 🏛️ Architecture & Philosophy: The Zero-Pollution Mandate

Traditional agent workflows clutter project repositories with redundant configuration folders (`.cursor/rules/`, `.agents/skills/`, `.vscode/`, `.github/copilot-instructions.md`, etc.), creating tech debt and documentation debt.

**GUIDELINES** enforces a strict, clean architectural pattern:

1. **Single Source of Truth (SSOT):** All rules, engineering standards, and modular capabilities reside centrally in this single repository.
2. **Zero In-Project Pollution:** No local skill folders or repetitive rule sets are ever copied or committed into client repositories (the only intentional project-level contracts are `PRODUCT.md`/`DESIGN.md` when a design system is requested, or `.gitignore`-d `.agent/` / `.agents/product-marketing.md` context files).
3. **Single-File Bridge (`AGENTS.md`):** A single, declarative `AGENTS.md` file placed at the client project root links the verified tech stack to the central capabilities dynamically.
4. **Cross-Platform & Tool-Agnostic:** Operates seamlessly across **Windows, macOS, and Linux**, directly supporting **Cursor, Claude Code, Antigravity, OpenAI Codex, and Windsurf**.

---

## 📂 Directory Structure

```text
GUIDELINES/
├── MASTER_AGENT_CONSTITUTION.md       # Core AI Constitution, System Persona & Execution Disciplines
├── PROJECT_AGENT_TEMPLATE.md          # Universal, cross-platform AGENTS.md template for projects
├── PROJECT_AGENT_GENERATOR_PROMPT.txt # Read-only prompt to inspect stacks and auto-generate AGENTS.md
├── rules/                             # Global Execution, Verification, Security, SEO & Browser Rules
├── archive/                           # Legacy archived modules (canvex, openseo)
├── skills/                            # On-Demand Specialized Engineering Skills
│   ├── master-orchestrator/           # Intent router & multi-skill orchestration engine
│   ├── bespoke-frontend-master/       # Bespoke design tokens, anti-AI-slop UI, a11y & motion
│   ├── resilient-backend-architect/   # Concurrency safety, rate limiting, idempotency & Zod contracts
│   ├── modern-data-engineer/          # Drizzle ORM, Prisma, PostgreSQL, pgvector & migrations
│   ├── fullstack-security-auditor/    # OWASP Top 10, Auth/RBAC, sanitization & DevSecOps
│   ├── ecommerce-payments-engine/     # Integer cent math, Stripe, Iyzico & order state machines
│   ├── seo-growth-architect/          # Technical SEO, JSON-LD schemas, Core Web Vitals & analytics
│   ├── saas-growth-marketing/         # Positioning, conversion copy, CRO, pSEO & launch strategy
│   ├── freelance-b2b-outbound/        # 4-branch prospecting, cold outbound & sales negotiation
│   ├── tr-marketplace-sales/          # R10.net commercial threads, Bionluk 3-tier gigs & 60s replies
│   ├── b2b-data-productization/       # B2B list cleaning, deduplication, ICP scoring & packaging
│   ├── autonomous-task-auditor/       # Autonomous research, dynamic self-auditing & self-healing
│   ├── critical-idea-evaluator/       # Cognitive bias, first-principles & red-team critique engine
│   ├── superpowers-execution-harness/ # Multi-language i18n, 4-pillar QA auditing & verification gates
│   ├── create-design-md/              # 60-30-10 palettes, typography scales & DESIGN.md generation
│   ├── image-generation-studio/       # Text-free studio lighting asset generation directives
│   ├── social-media-engine/           # Multi-project social media carousels & animated Reels
│   ├── remotion-shorts-skill/         # JSON-driven 1080x1920 kinetic-text Remotion shorts
│   ├── remotion-best-practices/       # Remotion React composition, captions & rendering guide
│   ├── motion-craft/                  # 3-layer video/UI choreography, beat-sync & GPU-safe rules
│   ├── tr-viral-animasyon-shorts/     # Data-backed Turkish 9:16 2D animated Shorts & MP4 renderer
│   ├── video-shotcraft/               # Remotion product promos, 124 shot cards & Ink Press template
│   ├── hyperframes/                   # HTML-to-video render contract & GSAP timeline engine
│   ├── hyperframes-motion-doctrine/   # Multi-scene continuity, vector ledger & Seam Gate law
│   ├── hyperframes-captions-overlay/  # Drop/rail/embed captions overlay doctrine
│   ├── hyperframes-seam-craft/        # Scene-to-scene seam compositing & white-flash guard
│   ├── hyperframes-style-sampling/    # Proven video style templates (Collage, Finance, 3D)
│   ├── hyperframes-reverse-any-video/ # Frame-by-frame video reconstruction in HyperFrames
│   ├── rea-video/                     # Video reverse-engineering (footage/AI/overlays/audio)
│   ├── antigravity-guide/             # Antigravity CLI, subagents & background task orchestration
│   ├── simple-issue-description/      # Plain-language, behavior-focused issue & PR summarization
│   └── humanizer/                     # 26-pattern AI writing detector & natural human prose rewriter
└── README.md
```

---

## 🧩 Specialized Skills Catalog

| Skill | Domain & Key Responsibilities |
| :--- | :--- |
| **`master-orchestrator`** | Analyzes user prompt intent, automatically determines architectural requirements, and coordinates skill loading order. |
| **`bespoke-frontend-master`** | Rejects generic "AI slop" templates; enforces project-specific visual identity, semantic tokens, micro-interactions, and WCAG 2.2 AA accessibility contracts. |
| **`resilient-backend-architect`** | Builds fault-tolerant, concurrency-safe, idempotent, rate-limited APIs with strict Zod schema validation. |
| **`modern-data-engineer`** | Designs production schemas with Drizzle ORM / Prisma, PostgreSQL indexing, migration safety, and pgvector pipelines. |
| **`fullstack-security-auditor`** | Inspects OWASP Top 10 vulnerabilities, session/JWT lifecycles, RBAC authorization gates, and sensitive secret hygiene. |
| **`ecommerce-payments-engine`** | Enforces integer cent math (preventing float precision loss), Stripe/Iyzico gateways, cart calculation, and reservation lifecycles. |
| **`seo-growth-architect`** | Audits Core Web Vitals, builds Schema.org JSON-LD structured data, dynamic OpenGraph assets, and crawl budgets. |
| **`saas-growth-marketing`** | Manages `.agents/product-marketing.md` context, conversion copywriting, CRO, pSEO, free tools, and directory rules. |
| **`freelance-b2b-outbound`** | Runs 4-branch prospecting, multi-channel cold outbound (email/WhatsApp/R10), and sales negotiation playbooks. |
| **`tr-marketplace-sales`** | Builds R10.net commercial sales threads, Bionluk 3-tier gig listings, and 60-second buyer first replies. |
| **`b2b-data-productization`** | Normalizes, deduplicates, ICP-scores, and packages raw B2B CSV/Excel lists into verified data products. |
| **`autonomous-task-auditor`** | Independently verifies live file changes against implementation goals and triggers autonomous self-healing upon errors. |
| **`critical-idea-evaluator`** | Evaluates ideas, plans, and decisions using 180+ cognitive biases, first-principles deconstruction, and red-teaming. |
| **`superpowers-execution-harness`** | Governs multi-language i18n completeness, strict type checking, and empirical compiler/test verification gates. |
| **`create-design-md`** | Bootstraps a comprehensive, accessible design token contract (`DESIGN.md`) using the 60-30-10 color rule. |
| **`image-generation-studio`** | Generates prompt matrices for commercial studio renders, clean floor shadows, and isolated product photography (zero text). |
| **`social-media-engine`** | Directs multi-project organic social growth, 3-slide carousels, and full-article animated Reels. |
| **`remotion-shorts-skill`** | Renders JSON-driven 1080x1920 kinetic-text shorts with safe-zone checks, cover frames, and optional WoopSocial posting. |
| **`remotion-best-practices`** | Provides Remotion React video composition, captions, Studio preview, and rendering best practices. |
| **`motion-craft`** | Enforces 3-layer video/UI choreography, 1/3 spatial/simultaneous limits, beat-sync cutting, and 10 GPU-safe UI rules. |
| **`tr-viral-animasyon-shorts`** | Produces continuous-transition 9:16 Turkish 2D animated Shorts with 3 visual themes, visual self-QA, and MP4 output. |
| **`video-shotcraft`** | Builds Remotion product promo videos from real captures, 124 shot cards, Ink Press template, and Freesound SFX. |
| **`hyperframes`** | Renders HTML/GSAP compositions to video with frame-accurate seeking and Studio editing support. |
| **`hyperframes-motion-doctrine`** | Enforces HyperFrames multi-scene continuity, vector ledger, carriers, and Seam Gate verification. |
| **`hyperframes-captions-overlay`** | Defines the `drop`/`rail`/`embed` caption model and true-center overlay law for HyperFrames videos. |
| **`hyperframes-seam-craft`** | Ensures render-correct scene-to-scene seams and `#root` white-flash protection in HyperFrames. |
| **`hyperframes-style-sampling`** | Creates new episodes in proven video styles (Collage, Finance, Science, 3D Brand, 3D True Crime). |
| **`hyperframes-reverse-any-video`** | Rebuilds any reference video frame-for-frame as an editable HyperFrames project. |
| **`rea-video`** | Reverse-engineers reference videos across footage origin, overlays, audio, and remake execution plans. |
| **`antigravity-guide`** | Reference manual for Google Antigravity, subagent delegation, and background daemon scheduling. |
| **`simple-issue-description`** | Converts rough bug reports, PRs, or feature notes into concise, behavior-focused plain-language issues. |
| **`humanizer`** | Strips 26 structural and lexical AI writing tells (*not-X-but-Y*, forced triads, inflated claims, chatbot residue) while preserving facts and voice. |

---

## 🚀 Quick Start Guide

### 1. Clone the Central Hub
Clone this repository to a persistent local directory on your machine:

```bash
# Windows
git clone https://github.com/CanKStar0/GUIDELINES.git C:/GUIDELINES

# macOS / Linux
git clone https://github.com/CanKStar0/GUIDELINES.git ~/GUIDELINES
```

### 2. Link Antigravity Runtime (Multi-PC SSOT Sync)
Link `~/.gemini/config/skills` and `~/.gemini/config/rules` directly to your cloned repo so `git pull` updates everything automatically across all machines:

```powershell
# Windows (PowerShell - replaces existing folders with Directory Junctions)
New-Item -ItemType Junction -Path "$env:USERPROFILE\.gemini\config\skills" -Target "C:\GUIDELINES\skills"
New-Item -ItemType Junction -Path "$env:USERPROFILE\.gemini\config\rules"  -Target "C:\GUIDELINES\rules"
```

```bash
# macOS / Linux
ln -s ~/GUIDELINES/skills ~/.gemini/config/skills
ln -s ~/GUIDELINES/rules  ~/.gemini/config/rules
```

---

### 3. Connect Your Project (Zero Bloat)

Copy [PROJECT_AGENT_TEMPLATE.md](./PROJECT_AGENT_TEMPLATE.md) into your project root as **`AGENTS.md`**:

```markdown
# Developer Instructions (Project AI Constitution)

<!-- DCM_GLOBAL_GUIDELINES_ROOT: /path/to/GUIDELINES -->

## 📌 Scope & Project Definition
- **Project:** MyAwesomeProject
- **Root:** /path/to/project
- **Objective:** Production-grade web application

## 🏛️ Central Reference & Single Source of Truth
- **Master Constitution:** <GLOBAL_GUIDELINES_ROOT>/MASTER_AGENT_CONSTITUTION.md
- **Global Skills:** <GLOBAL_GUIDELINES_ROOT>/skills/

### Active Project Skills:
- Frontend & UI ➔ <GLOBAL_GUIDELINES_ROOT>/skills/bespoke-frontend-master/SKILL.md
- Backend & API ➔ <GLOBAL_GUIDELINES_ROOT>/skills/resilient-backend-architect/SKILL.md
- Security      ➔ <GLOBAL_GUIDELINES_ROOT>/skills/fullstack-security-auditor/SKILL.md
```

*(Alternatively, run the [PROJECT_AGENT_GENERATOR_PROMPT.txt](./PROJECT_AGENT_GENERATOR_PROMPT.txt) prompt in your AI tool to automatically inspect the tech stack and generate this file in 5 seconds).*

---

### 4. Tool Compatibility Matrix

* **Antigravity / Gemini CLI:** Automatically discovers `AGENTS.md` at root and applies the persona and skills.
* **Cursor:** Reads root `AGENTS.md` natively as the project-wide system instruction.
* **Claude Code:** Automatically indexes `AGENTS.md` on startup as project context.
* **GitHub Copilot / OpenAI Codex:** Uses `AGENTS.md` as the open-standard context baseline.

---

## 📄 License

Distributed under the [MIT License](LICENSE).
