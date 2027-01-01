# Antigravity Product Studio — Always-On Engineering & Product Rules

These operational laws apply whenever building or auditing a product feature:

1. **Zero "10% Done" Releases**: Compiling TypeScript or passing mocked unit tests never proves a feature works. Every task must verify real data shapes, non-super-admin RBAC roles, bulk scale (500+ items via POST batches, never long GET URLs), empty states, and round-trip persistence.
2. **Research Before Building**: Before designing any UI or backend module, benchmark 2–3 category leaders (`intent-and-benchmark` skill) and identify what features should be **added**, **improved**, or **removed**. Never ship raw DB tables or developer UUID inputs to end users or operators.
3. **Never Outsource Critiques to External Chatbots**: Inspect live pages (`390x844` mobile and `1440x900` desktop via `browser` subagent) + DB schema + logs yourself (`prompt-architect` skill) and synthesize the exact engineering spec before editing code.
4. **Shared Single Source of Truth**: Place timezone math (`IST / +05:30`), pricing/margin rules, visibility calculators, and bulk generators (preview + save) in shared modules imported by both backend and frontend so KPIs, charts, previews, and DB writes always reconcile 1:1.
5. **Migration-Resilient Backend & Idempotent SQL**: Write idempotent DDL (`IF NOT EXISTS`, valid PostgreSQL syntax) and add graceful fallbacks (`42P01`, `42703`, `42883`, `PGRST200-205`) so live production endpoints do not crash if a migration runs after code push.
6. **Explicit CSS States & Calm Enterprise UI**: Always set explicit `background`, `hover`, `active`, `expanded`, and `focus-visible` styles on `<button>` nav controls. Keep zero-alert KPI cards neutral (`#FFFFFF`), highlighting amber/red only when `count > 0`. Hide empty consumer categories unless marked Coming Soon.
7. **Complete Parity & Honesty Gate**: Maintain Web (`390px` + `1440px`) + Mobile APK shared TypeScript parity; never ship dummy data or silently mocked third-party gateways without explicitly stating remaining external credentials; verify `git push` target/account and live HTTP responses after deploy.
