---
name: superpowers-execution-harness
description: "Enforces strict compiler verification gates (Exit Code 0), multi-language i18n key parity, Hermes error memory, and 4-pillar QA auditing."
---

# 🚀 Superpowers Execution Harness — Engineering Discipline, Memory & Verification Gates

This skill enforces high-discipline execution, eliminates shallow/hasty patching, prevents redundant tool loops, minimizes shell waste, and establishes strict empirical verification gates and multi-language parity.

---

# HARD BANS — EXECUTION & QUALITY GATES

> **SSOT Pointer:** Strict TypeScript (`no any`, `no @ts-ignore`/`@ts-nocheck`, `declare module 'react'` for new HTML attributes), 2-Stage Real Runtime Verification, `attempts >= 3` Cumulative Circuit Breaker, Expanded Destructive Command Ban, and Hermes Memory / 4-Tier Context rules are defined canonically in [rules/02_code_integrity_and_verification.md](../../rules/02_code_integrity_and_verification.md) and [rules/memory-management.md](../../rules/memory-management.md). Do not bypass them; this skill adds the execution & i18n gates below:

### 1. Mocking Everything / Code-Only Testing is BANNED
- ❌ **Prohibited:** Writing unit tests that mock the DB/service/fetch and assert trivialities, or treating `tsc --noEmit` / `npm run build` as runtime proof.
- ✅ **Mandatory:** Test real behavior end-to-end (live HTTP + real DB for backend; Playwright or `browser` subagent/`browsermcp` + reload persistence for UI).

### 2. Blind File Overwrites (No Pre-Read) are BANNED
- ❌ **Prohibited:** Rewriting an entire file from chat memory without reading the live file first.
- ✅ **Mandatory:** Inspect the target file first and apply surgical edits.

### 3. Partial Multi-Language Updates are BANNED
- ❌ **Prohibited:** Adding keys to `en.json` while leaving `tr.json`, `nl.json`, or other locale dictionaries out of sync.
- ✅ **Mandatory:** Update all active locale files simultaneously with 100% key parity.

---

# THE 4 VISUAL & INTERACTIVE QA PILLARS + ROOT-CAUSE CLUSTERING

1. **Pillar 1: Layout & CSS Integrity:** Zero horizontal scroll (`overflow-x`), WCAG AA contrast, consistent border-radius tokens.
2. **Pillar 2: DOM & Content Integrity:** Zero blank screens, meaningful and contextual Empty States on null data.
3. **Pillar 3: Asset & Resource Integrity:** Zero broken images (`img.complete && naturalWidth > 0`), zero 404 font or bundle errors.
4. **Pillar 4: Runtime & Interaction Integrity:** Zero uncaught `console.error` or `window.onerror`, fully tested interactive modals, dropdowns, and form submissions.

### 🔴 0-Token Root-Cause Clustering
- Do not dump 500+ lines of raw test logs into LLM context.
- Cluster errors into 5–8 high-level categories (`P0 Crash`, `API 401`, `Mobile Cutoff`, `Type Mismatch`) for actionable resolution.
