# Antigravity Product Studio

A practical, battle-tested **Product Engineering Playbook, Antigravity Plugin, and Autonomous `run_workflow` Pipeline** built directly from the real lessons of scaling a full-stack consumer + operations platform (Storefront Web, Android APK, Delivery Partner Portal, Operations Console ERP, NestJS Backend, and PostgreSQL/Supabase) across 97 iterative founder & operator sessions.

## Why This Exists

Normally, founders end up trapped in a slow manual loop:
1. Give a short feature idea to an AI coding agent.
2. Receive a "10% done" surface implementation that misses real workflows, fails under 500+ records, or breaks on mobile (`390x844`).
3. Take screenshots, paste them into ChatGPT to ask *"what's wrong and what do top apps do?"*, then copy a 400-line prompt back into the IDE.

**Antigravity Product Studio eliminates that external loop.**
It gives Antigravity the **exact mental model, research-first workflow, internal visual critique + prompt synthesizer, enterprise engineering guardrails, and verification gates** needed to go from a short direction directly to a verified, production-grade implementation—with zero extra API keys beyond your Antigravity account.

---

## Repository Structure

```text
antigravity-product-studio/
├── README.md                              # Overview, architecture, & installation
├── PLAYBOOK.md                            # Complete generalized Behavioral & Product Engineering Manual
├── dataset/
│   ├── societyfarms-lessons.jsonl         # 24 ML-style (signal -> failure -> root cause -> invariant rule) examples
│   └── benchmarks.md                      # Domain feature & UX matrices (Quick-Commerce, Ops ERP, Logistics, Catalog)
├── plugin.json                            # Native Antigravity plugin manifest
├── rules/
│   └── AGENTS.md                          # Always-on rules enforcing zero dummy data, DB safety & full verification
├── skills/
│   ├── intent-and-benchmark/SKILL.md      # Decodes brief/bilingual/screenshot intent + researches market leaders
│   ├── prompt-architect/SKILL.md          # Internal ChatGPT-replacement: audits UI/DB/code & generates exact specs
│   ├── enterprise-builder/SKILL.md        # Shared-first, migration-resilient, mobile+web+APK implementation rules
│   └── e2e-visual-verifier/SKILL.md       # Browser inspection (390x844 & 1440x900) + build/test/live deploy gate
└── workflows/
    ├── feature_autopilot.py               # 5-stage run_workflow pipeline: Intent -> Benchmark -> Spec -> Build Plan
    └── visual_and_e2e_audit.py            # Parallel route/viewport auditor emitting prioritized fix prompts
```

---

## Installing Inside Antigravity

### Option A — Global User Plugin (Available in Every Project)
Copy or symlink this repository directory into Antigravity's global plugin root:
- **Windows (PowerShell)**:
  ```powershell
  New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\plugins" | Out-Null
  # Copy or junction into ~/.gemini/config/plugins/antigravity-product-studio
  ```
- **macOS / Linux**:
  ```bash
  mkdir -p ~/.gemini/config/plugins
  ln -s "$(pwd)" ~/.gemini/config/plugins/antigravity-product-studio
  ```

### Option B — Per-Workspace Team Setup
Clone or place under `.agents/plugins/antigravity-product-studio` inside any product repository so Antigravity discovers its rules, skills, and `plugin.json` automatically.

---

## How to Use It Day-to-Day

Just give a short direction in Antigravity chat—for example:
- *"Audit the Customer Checkout & Subscriptions flow on mobile (`390px`) and upgrade it to Blinkit standard."*
- *"Operators say catalog bulk update is slow and confusing—research, critique live screenshots, write the spec, and fix it end-to-end."*
- *"Run `visual_and_e2e_audit.py` against our live web + admin console and fix every P0/P1 finding."*

Antigravity will automatically:
1. Decode **Founder + Operator + Delivery + Customer** intent (`intent-and-benchmark`).
2. Inspect live pages in headless/DevTools browser (`390x844` + `1440x900`), DB schema, and codebase, then synthesize the full architectural prompt internally (`prompt-architect` — no ChatGPT needed).
3. Implement backend + shared logic + migrations (with graceful unapplied-SQL fallbacks) + frontend/mobile parity (`enterprise-builder`).
4. Run full typechecks, tests, production builds, git push verification, and post-deploy checks (`e2e-visual-verifier`).
