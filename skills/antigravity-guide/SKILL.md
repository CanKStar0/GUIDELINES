---
name: antigravity-guide
description: "Comprehensive guide, quick reference, and sitemap for Google Antigravity (AGY), CLI, IDE, subagents, swarms, workflows, and background scheduling."
---

# 🚀 Google Antigravity (AGY) Quick Reference & Guide

Google Antigravity (AGY) is an agentic AI coding environment equipped with autonomous subagent delegation, multi-agent swarms, Python workflow orchestration, background scheduling, MCP/marketplace integrations, and interactive generative UI rendering.

---

## 🛠️ 1. Subagent, Swarm & Workflow Orchestration

- **`define_subagent` / `invoke_subagent`:** Launches background subagents (`Model: "inherit" | "flash_lite" | "flash" | "pro"`, `Workspace: "inherit" | "branch" | "share"`). Pass `"flash"` by default for `browser` subagents.
- **`manage_subagents` / `send_message`:** Inspects (`list`), terminates (`kill` / `kill_all`), or messages active subagents.
- **`swarm`:** Coordinates a shared-board team (`status`, `models`, `add`, `model`, `kill`, `title`). Only use when `/swarm` is invoked, a skill instructs it, or a swarm is already active.
- **Delegation Invariants (SSOT: `rules/02_code_integrity_and_verification.md`):** Fresh subagents and `swarm` workers do not inherit conversation rules automatically. Every coding/verification brief must explicitly pass strict typing (`no as any`), the destructive command ban, and the remaining parent `attempts` budget (`attempts >= 3` halts). Always verify subagent file/command claims against live disk files and observed outputs (`BROWSER_HOST_FACTS` for browser tasks).
- **`run_workflow`:** Runs a Python orchestration script (`agent`, `parallel`, `pipeline`, `phase`) for large fan-outs or staged pipelines.
- **`ask_question`:** Prompts the user with structured single/multi-select clarifications before proceeding on ambiguous requirements.

---

## ⏰ 2. Background Scheduling & Timers (`schedule`)

- **One-Shot Timers (`DurationSeconds`):** High-priority wakeup after a delay (never use shell `sleep`).
- **Recurring Cron (`CronExpression`):** Runs automated checks (`"*/5 * * * *"`). Manage active tasks with `manage_task` (`list`, `status`, `send_input`, `kill`).

---

## 🔌 3. MCP Servers & Marketplace

- **`list_plugin_accounts`:** Checks connected plugin accounts (`AGY_ACCOUNT=<account>` for multi-account CLIs).
- **`call_mcp_tool` / `list_resources` / `read_resource`:** Calls lazy-loaded MCP tools after reading their schema in `<appDataDir>\mcp\<serverName>\`.
- **`search_marketplace`:** Searches plugins and skills in the Agent Marketplace; suggest via `<plugin-card catalog-id="<id>"></plugin-card>` without installing directly.

---

## 📑 4. Artifact, Rules & Generative UI Architecture

- **Artifacts & Scratch:** Reports and plans live in `<appDataDir>\brain\<conversation-id>/`; temporary scripts live in `scratch/` under that folder.
- **Rule Discovery:** Antigravity loads `GEMINI.md`, `AGENTS.md`, `.agents/rules/*.md`, and `~/.gemini/GEMINI.md` (skills load from `~/.gemini/config/skills/` via `skills.json`).
- **Generative UI:** The built-in `generative_ui` skill renders interactive HTML/Tailwind widgets inline or in standalone viewer panels.
