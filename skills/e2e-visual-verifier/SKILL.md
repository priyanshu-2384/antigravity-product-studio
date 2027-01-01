---
name: e2e-visual-verifier
description: >-
  Mandatory final quality gate before reporting any feature complete. Verifies all
  workspace builds, tests, git owner/remote push, live HTTP health, and real browser
  screenshots (390x844 mobile and 1440x900 desktop).
---

# End-to-End & Visual Acceptance Verifier

Never declare a change "done" based solely on reading code or compiling one package.

## Verification Checklist

1. **Workspace Build & Test Gate** *(adapt commands per repo)*:
   - Build shared packages first.
   - Run backend build + full test suite (all suites, verifying **new** unit/integration specs for the changed behavior pass with zero skipped assertions).
   - Run frontend `tsc && vite build` verifying zero TypeScript or CSS minifier warnings.
   - Run mobile `tsc --noEmit` to confirm zero cross-platform breakage.
2. **Visual & Browser Gate** *(for UI / UX / Storefront / Admin changes)*:
   - Use the `browser` subagent to open the rendered route(s) in:
     - **Mobile (`390x844`)**: verify zero horizontal overflow, clean card alignment, reachable bottom nav/CTA buttons, no clipped modals, readable contrast.
     - **Desktop (`1440x900`)**: verify sidebar hover/expanded/active colors, aligned tables, responsive grids, zero console/network errors, zero broken images, and accurate empty/zero states.
   - If any visual or functional defect appears, fix it BEFORE returning to the user.
3. **Git & Deployment Gate**:
   - Inspect `git config user.name`, `git config user.email`, and `git remote -v` to confirm personal repo ownership before committing/pushing.
   - Ensure no secrets, PATs, `.env` files, or scratch dumps are staged (`git status -s`).
   - Push to target branch and verify live production endpoints return expected HTTP `200` status and real JSON payloads.
4. **Honest Final Report**:
   - Cite only directly observed file paths, symbol names, build/test counts, and HTTP results.
   - Highlight any manual prerequisite (such as pasting a new `.sql` migration in Supabase or configuring external production keys) cleanly at the end.
