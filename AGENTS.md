# GUIDELINES Repository Instructions

- **Purpose:** Central Single Source of Truth (SSOT) for global agent rules (`rules/`) and on-demand skills (`skills/`), junction-linked to `~/.gemini/config/`.
- **Structure Rules:**
  - Keep `SKILL.md` files concise; place bulky catalogs or examples in `skills/<name>/references/`.
  - Keep `rules/` generic and project-agnostic (never hardcode client project CSS classes or domain-specific assumptions).
  - Never duplicate verification/circuit-breaker/anti-sycophancy prose across multiple files; keep one canonical SSOT and cross-reference it.
  - Preserve existing comments/docstrings unless part of a fix, and verify all relative Markdown links and YAML frontmatter (`name`, `description`) after edits.
