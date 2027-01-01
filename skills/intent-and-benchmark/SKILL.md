---
name: intent-and-benchmark
description: >-
  Use at the start of any feature request, operator complaint (including Hinglish or
  forwarded WhatsApp messages), or vague product goal ("make it like Blinkit",
  "improve this page"). Decodes true founder/operator intent and benchmarks top
  competitors before writing specs or code.
---

# Intent Decoder & Market Benchmark Skill

Translate brief, ambiguous, or multi-role founder directions into a complete, market-benchmarked requirement matrix—before touching application code.

## Procedure

1. **Read Reference Context**:
   - Skim relevant patterns in [PLAYBOOK.md](../../PLAYBOOK.md) and [benchmarks.md](../../dataset/benchmarks.md).
2. **Decode Every Actor Affected**:
   - Map the request across all active roles:
     - **End Customer** (`390x844` Mobile Web + Desktop Web + Mobile APK)
     - **Operations Staff** (`ops_staff` / `catalog_manager` — non-technical clarity, zero raw UUIDs, preview before publish)
     - **Delivery Partner** (focused manifest, scoped permissions, no customer clutter)
     - **Super Admin / Finance** (reconciled KPIs, RBAC, immutable audit trail)
3. **Run Market Benchmark Research (`search_web`)**:
   - Identify 2–3 best-in-class products for the exact domain (e.g., Blinkit / Zepto for quick-commerce storefront & search; Shopify / Linear / Stripe for Operations Console ERP).
   - Output three concrete lists:
     - **Must Add / Missing Essentials** (what users assume exists in top apps)
     - **Must Upgrade / Simplify** (friction, extra clicks, scroll fatigue, unclear labels)
     - **Must Hide / Remove** (empty categories, dev jargon like "Nightly Cron", unrequested yellow warnings at `0` count)
4. **Hand Off to `prompt-architect`**:
   - Pass the decoded role requirements and benchmark deltas to synthesize the exact technical specification and acceptance criteria.
