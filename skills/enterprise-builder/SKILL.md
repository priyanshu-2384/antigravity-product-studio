---
name: enterprise-builder
description: >-
  Implementation discipline for full-stack TypeScript/NestJS/React/Expo/Supabase apps.
  Use when coding features or bug fixes to guarantee shared logic, scale-safe bulk APIs,
  migration resilience, RBAC accuracy, and zero regression across web and APK.
---

# Enterprise Full-Stack Builder

Execute the synthesized specification cleanly without taking "10% done" shortcuts.

## Engineering Guardrails

1. **Shared Logic First**:
   - Implement formatting, validation, preview builders, visibility checks, and date/timezone (`IST +05:30`) logic once in the shared package (`packages/shared` + any backend mirror) before writing endpoints or UI components.
   - Rebuild the shared package before typechecking backend, web, or mobile.
2. **Backend & Database Safety**:
   - Batch bulk writes in chunks (`200–250` rows) via `POST` JSON bodies or transactional Postgres RPCs—never unbounded `GET` query params.
   - Guard new table/column reads/writes (`42P01`, `42703`, `42883`, `PGRST200-205`) with explicit fallback behavior until migrations are run, and document any new `.sql` file clearly for the user.
   - Enforce real RBAC permissions (`ops_staff`, `catalog_manager`, `delivery_staff`, `super_admin`) and write `audit_logs` on sensitive mutations.
   - Keep required compile-time `@types/*` in `dependencies` if production builds run `nest build` under `NODE_ENV=production`.
3. **Frontend & Mobile Discipline**:
   - Never leave `<button>` nav/accordion controls without explicit `background`, `:hover`, `:focus-visible`, `.expanded`, and `.active` CSS rules.
   - Maintain fixed card heights / layout stability when cart or badge state toggles on `390x844` mobile.
   - Replace silent background triggers with clear progress, counts (`created`, `updated`, `skipped`, `errors`), confirmation modals, and direct links.
   - Verify no unused imports or locals fail `tsc` (`noUnusedLocals`).
4. **Windows PowerShell 5.1 Shell Hygiene**:
   - Never use `&&`, `||`, `rg`, or `head`; chain sequential checks with `; if ($LASTEXITCODE -eq 0) { ... }` and use `Select-String` / `Get-ChildItem`.
5. **Reference Lessons**:
   - Check matching scenarios in [societyfarms-lessons.jsonl](../../dataset/societyfarms-lessons.jsonl) before solving catalog import, bulk edit, image upload, dashboard analytics, or bulk generator tasks.
