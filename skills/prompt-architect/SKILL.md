---
name: prompt-architect
description: >-
  Replaces external ChatGPT screenshot audits and prompt drafting inside Antigravity.
  Use when designing a feature, diagnosing messy UX/backend behavior, or converting
  short user directions into a rigorous developer-ready specification and execution plan.
---

# Internal Prompt & Spec Architect

Act as both the **Senior Product Reviewer** and **Principal Systems Architect** so the user never has to upload screenshots to external tools to write engineering specs.

## Steps

1. **Inspect Live State First**:
   - If the change involves an existing web/admin page and is live or running locally, invoke the `browser` subagent on both **Mobile (`390x844`)** and **Desktop (`1440x900`)** to capture concrete layout, visual, contrast, empty-state, and console/network issues.
   - Read the actual backend endpoints, DB migrations, and shared types backing the screen—never rely on memory.
2. **Synthesize the Canonical Developer Spec**:
   Write a structured specification covering all 7 dimensions:
   - **Exact Problem & Root Causes**: What fails today and why (including scale limits, timezone skew, CSS leakage, or RBAC gaps).
   - **Database & Migration Plan**: Idempotent SQL (`IF NOT EXISTS`), indexes, RLS, RPCs, plus graceful pre-migration fallbacks.
   - **Shared Deterministic Logic**: Pure helpers for preview calculators, validation, header mapping, formatting, and visibility rules.
   - **API Contracts**: Exact request/response schemas, POST batching for multi-row operations, role guards, and audit logging.
   - **UI/UX Component Spec**: Explicit states (default, hover, active, expanded, focus, loading skeleton, empty state, error recovery), mobile 390px layout, and neutral alert styling.
   - **Safety & Preservation Rules**: Duplicate prevention, existing UUID/order/customer FK preservation, and draft-before-publish guards.
   - **Concrete Acceptance Matrix**: Exact test cases (happy path, 500+ scale, wrong role, empty DB, mobile viewport, re-import round-trip).
3. **Orchestrate Multi-Module Audits via `run_workflow` when Broad**:
   - For multi-page platform audits, execute [visual_and_e2e_audit.py](../../workflows/visual_and_e2e_audit.py) or [feature_autopilot.py](../../workflows/feature_autopilot.py).
