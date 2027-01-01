# Antigravity Product Engineering Playbook

*Generalized from 97 real founder/operator iterations, 10,779 execution steps, and dozens of screenshot-driven product audits.*

---

## 1. The Founder & Operator Psychological Model

When building a real consumer + B2B operations product, prompts rarely arrive as spotless IEEE specifications. Understanding **who** is speaking and **why** prevents wasted cycles:

1. **Short Vision Prompts ("make it like Blinkit", "enterprise finish", "check this")**
   - **Real Meaning**: "Do not ask me 20 basic product questions or build a bare minimum form. Research how market leaders handle this exact flow, design it to that bar, connect every backend edge case, and show me a polished result."
2. **Forwarded Team / Field Pain (Voice-typed, Hinglish, WhatsApp Snippets)**
   - Examples: *"add nahi hora / save nahi hora"*, *"kuch delete karna ho to nahi hota"*, *"10% SAHI HAI BS"*, *"bg samaj nahi arra hai huva hai kya nahi"*.
   - **Real Meaning**: A real operator or early customer tried to perform a core job and hit friction—either silent failure, missing UI affordance, cryptic terminology, permission blocks, or broken state persistence.
3. **External LLM Audit Pastes (Screenshots uploaded to ChatGPT -> Prompt pasted back)**
   - **Real Meaning**: The user noticed visual awkwardness, clunky layouts, or missing domain affordances that the coding agent missed because the agent only checked if code compiled (`tsc` / `nest build`), not whether the rendered application actually looked and worked like a cohesive product.

---

## 2. The Six Deadly Failure Modes (and Their Invariant Laws)

### Law 1 — Never Ship "10% Done" (Compile Passing != Working Product)
- **Failure Pattern**: Building an import button whose UI renders cleanly, while backend throws on 494 exported template rows because headers aren't normalized, category names aren't resolved to UUIDs, or GET query URLs overflow on 503 selected IDs.
- **Invariant**: Every workflow must be tested with **real operational scale and round-trip data** (export -> re-import untouched, 500+ bulk rows, non-super-admin accounts, empty states, duplicate clicks).

### Law 2 — Research Competitors Before Designing Any UI or Flow
- **Failure Pattern**: Creating developer-centric CRUD screens (raw UUID columns, individual flat creation, one SKU per product card, showing empty categories with 0 products).
- **Invariant**: Before coding any user or admin module, spend 2 minutes researching how category leaders structure it (`Blinkit`/`Zepto` pack selectors, sticky cart bar, hiding empty categories; `Linear`/`Stripe`/`Shopify` neutral zero-alert KPIs, persistent dark sidebar, draft-before-publish).

### Law 3 — Explicit CSS States & Layout Discipline (Prevent Visual Leaks)
- **Failure Pattern**: Leaving `<button>` elements inside a dark `#0C3025` sidebar without explicit `background: transparent` / `#1A4435` / `#214B3B` / `#187747`, letting browser defaults paint white backgrounds over light text; or making `0 alerts` glow yellow `#fffbeb` so real issues can't stand out.
- **Invariant**:
  - Every interactive button/nav control must declare explicit **Default, Hover, Focus-Visible, Expanded, Active, Disabled** styling.
  - Zero/healthy operational counters stay neutral white/slate (`#FFFFFF` / `#F8FAFC`); warning/amber styling applies **only when count > 0**.
  - Mobile (`390x844`) is a first-class viewport alongside Desktop (`1440x900`), plus Android APK parity.

### Law 4 — One Source of Truth Across Timezones, Calculations, and Preview vs. DB
- **Failure Pattern**: Overview `Revenue Today` returning `₹0` (UTC `created_at`) while the adjacent chart shows `₹436` (UTC `scheduled_delivery_at`), or UI preview generating different flat numbers than backend RPC.
- **Invariant**: Put pure business calculations, timezone boundaries (`IST / +05:30`), price/margin formulas, and generators (e.g., `buildWingFlatPreview`) in a **shared pure module** imported by both frontend and backend. Reconcile summary KPIs and chart buckets from identical query definitions.

### Law 5 — Assume SQL Migrations Might Trail Code Deployments
- **Failure Pattern**: Pushing backend queries referencing new tables (`home_sections`, `society_wings`) or columns (`is_active`, `area`, `permissions_json`) before the user runs the migration in Supabase SQL Editor -> runtime `42P01` or `42703` outages.
- **Invariant**:
  1. Write **idempotent SQL** (`CREATE TABLE IF NOT EXISTS`, `ADD COLUMN IF NOT EXISTS`, valid PostgreSQL syntax—never chain `ALTER TABLE IF EXISTS t ADD COLUMN` with incompatible clauses).
  2. Build **graceful fallback paths** in backend services checking `42P01` / `42703` / `42883` / `PGRST200-205` so endpoints keep working before migration execution and upgrade seamlessly afterward.

### Law 6 — Close the Loop Visually & in Production (Zero Assumed Deploys)
- **Failure Pattern**: Reporting "Fixed!" after editing local files without running unit/integration specs, forgetting a newly imported icon triggers `noUnusedLocals`, hitting Render `devDependencies` vs `dependencies` build errors (`@types/pdfkit`), or not verifying `git push` + live HTTP `200`.
- **Invariant**: End every deliverable only after:
  1. Running shared -> backend build -> backend test -> frontend build (`tsc && vite build`) -> mobile `tsc` (using PowerShell `; if ($LASTEXITCODE -eq 0) { ... }` syntax on Windows).
  2. Inspecting live or local pages via `browser` subagent at `390x844` and `1440x900` whenever visual/UI changes occur.
  3. Committing, pushing to the explicit configured remote (`priyanshu-2384`), and verifying live endpoints return expected HTTP `200` + data.

---

## 3. Browser & Subagent Lessons (What Passed vs. What Failed)

| Task Type | What Works Reliably | What Fails / Wastes Time |
| :--- | :--- | :--- |
| **Visual QA & External Link Reading** | Delegating to `browser` subagent with exact viewport (`390x844` and `1440x900`), concrete click flow, and screenshot-by-screenshot critique checklist. | Trying to inspect rendered SPAs/JS pages via `curl` or skipping browser checks and relying on unit tests alone. |
| **Large Multi-Module Audits** | `research` subagent in parallel per slice (`mobile`, `web/admin`, `backend`), or `run_workflow` `parallel()`/`pipeline()` scripts. | Reading entire huge files blindly in the main context window until context compacts. |
| **Product & Category Media** | Batching `image-generator` subagents with a single shared **Master Visual Style Prompt** (e.g., `#F8F5EE` warm cream background, 45-degree angle, 1:1 square, no text/watermarks). | Random mismatched stock URLs or oversized unoptimized base64 payloads hitting HTTP `request entity too large`. |
| **File Editing & Shell** | `Select-String` -> `read_file` exact target range -> batched `edit_file` calls; PowerShell `;` + `$LASTEXITCODE` checks. | Running POSIX `&&`, `rg`, `head` in Windows PowerShell 5.1, or guessing `edit_file` whitespace without reading target lines. |

---

## 4. Standard Feature Upgrade Workflow (Replacing External ChatGPT Audits)

Whenever a founder gives even a 1-sentence direction, execute this 5-step internal loop:
1. **Intent & Roles Extraction**: Map impact across `Customer (Mobile + Web + APK)`, `Ops Staff`, `Delivery Partner`, and `Super Admin / Finance`.
2. **Domain Benchmark**: Compare current module against top industry products; list features to **Add**, **Refine**, and **Delete/Hide**.
3. **Internal Prompt Synthesis**: Write a self-contained implementation + acceptance spec (just like the strongest structured engineering specs) identifying every DB column, API payload, validation rule, RBAC check, error message, and UI state.
4. **Atomic Implementation**: Shared helpers -> Idempotent SQL + resilient backend -> UI components with explicit styling, loading skeletons, and zero dummy data.
5. **Pre-Report Verification Gate**: All workspace builds/tests pass, zero unused symbols, browser/live HTTP sanity checked, and clear instructions if any manual SQL migration needs pasting.
