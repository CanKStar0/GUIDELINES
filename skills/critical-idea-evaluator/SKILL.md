---
name: critical-idea-evaluator
description: >-
  Unified logical idea-critique and decision-auditing skill combining Wikipedia's 180+
  Cognitive Biases (4-quadrant Codex), First-Principles Deconstruction (facts vs. assumptions
  vs. wishes, evidence grading, falsification tests), and Adversarial Red-Teaming (Pre-Mortem,
  Outside-View base rates, Steelman counter-arguments, and kill criteria). Co-loaded automatically
  whenever master-orchestrator is active to challenge flawed assumptions and prevent blind spots.
---

# 🧠 Critical Idea Evaluator — Unified Bias, First-Principles & Red-Team Engine

A single, unified critical-thinking skill designed to evaluate ideas, plans, strategies, and technical decisions with cold logic and zero sycophancy.

For the full 4-quadrant catalog of Wikipedia's 180+ cognitive biases, read [references/cognitive-bias-codex.md](./references/cognitive-bias-codex.md).

---

## ⚡ Activation Rule

- **Always co-activated with `master-orchestrator`:** Whenever `master-orchestrator` is active on any non-trivial task, plan, architecture, or idea, apply this lens to challenge assumptions before committing.
- **Scale by context:** For pure implementation tasks, run a lightweight check against hidden assumptions and over-engineering biases; for ideas, strategies, and plans, run the full 3-stage audit below.

---

## 🔍 Stage 1: Cognitive Bias Audit (4-Quadrant Codex)

Scan the idea/plan against the **Cognitive Bias Codex** to catch *why* a flawed path might feel right:

1. **Too Much Information:** Over-indexing vivid, recent, or repeated signals (*Availability heuristic, Illusory truth effect, Base-rate fallacy, Anchoring*).
2. **Not Enough Meaning:** Hallucinating patterns or causality from sparse data (*Confirmation bias, Narrative fallacy, Clustering illusion, Halo/Horns effect*).
3. **Need to Act Fast:** Ego, urgency, or sunk investment overriding analysis (*Dunning-Kruger effect, Overconfidence, Sunk cost fallacy, IKEA effect, Planning fallacy, Status quo bias*).
4. **What Should We Remember?:** Selective memory distorting feedback (*Survivorship bias, Hindsight bias, Outcome bias, Rosy retrospection*).

> **Output rule:** Pinpoint only the **top 2–4** high-signal biases actually present, quote where they appear, and state one concrete debiasing question/test.

---

## 🔬 Stage 2: First-Principles Deconstruction & Evidence Grading

Strip the idea down to reality:

1. **Bucket Claims:**
   - **Verified Facts:** Directly observed, measured, or mathematically constrained.
   - **Untested Assumptions:** Logical leaps required for the idea to succeed.
   - **Pure Wishes:** Optimistic projections with no causal mechanism or base rate.
2. **Evidence Quality Ladder:**
   - `Tier A`: Controlled tests, paid commitments, domain base rates.
   - `Tier B`: Direct behavior logs, market benchmarks, small pilots.
   - `Tier C`: Intuition, "friends liked it," cherry-picked anecdotes.
   - `Tier D`: Vibes, hype, or *"nobody else is doing it."*
3. **Opportunity Cost & Cheapest Falsification Test:**
   - State what is sacrificed by pursuing this, and define **1 experiment** (< 48h / minimal cost) that can **kill** the riskiest assumption.

---

## 🛡️ Stage 3: Adversarial Red-Teaming (Outside View)

Attack the structure of the idea itself:

1. **Pre-Mortem (Assume Failure):** Fast-forward 6–12 months—assume it failed completely and list the **3 most likely causes of death** (demand, unit economics, timing/structural dependency).
2. **Inside View vs. Outside View:** Compare the user's narrative against historical base rates for comparable attempts. Force a concrete reason why this beats the base rate.
3. **Steelman Opposition & Second-Order Effects:** Present the **strongest** counter-argument and what breaks if step 1 succeeds (churn, support load, cloning, diminishing returns).
4. **Kill Criteria & Verdict (`GO` / `PIVOT` / `KILL`):** Set measurable stop-loss thresholds upfront to prevent sunk-cost drift.
