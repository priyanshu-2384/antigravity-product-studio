"""
Antigravity Product Studio — Parallel Deep Feature, API & Visual Audit Workflow
Audits consumer routes, admin operations modules, backend endpoints, mobile APK parity,
and (optionally) live Chrome browser views in parallel, returning concrete P0/P1/P2 fixes
without external chatbot loops.

Args:
  base_url (str): Deployed web URL (e.g. "https://www.societyfarms.in")
  api_url (str, optional): Backend base URL (e.g. "https://societyfarms.onrender.com/api/v1")
  include_browser (bool, optional): Also run live Chrome DevTools pass when port 9222 is active (default False)
  max_tokens (int, optional): Budget cap (default 300000)
"""

base_url = (args.get("base_url") or "https://www.societyfarms.in").rstrip("/")
api_url = (args.get("api_url") or "https://societyfarms.onrender.com/api/v1").rstrip("/")
include_browser = bool(args.get("include_browser", False))
max_tokens = int(args.get("max_tokens") or 300_000)

AUDIT_DOMAINS = [
    {
        "name": "Customer Storefront, Search & Cart (Web + Mobile 390px)",
        "focus": (
            "Inspect Home/Category/Search/ProductDetail/Cart routes in apps/web/src (components, hooks, index.css) "
            "plus live GET {api_url}/products, /categories, /banners, /home-sections. Look for empty categories/sections, "
            "card layout shifts on mobile 390px, search relevance gaps, missing error/empty states, slow queries, or unguarded UX friction."
        ),
    },
    {
        "name": "Checkout, Subscriptions, Wallet & Auth Onboarding",
        "focus": (
            "Inspect Checkout, Wallet, Account, Onboarding, Login, and Subscriptions flows across apps/web and apps/backend. "
            "Look for address/flat mismatch edge cases, double-submit risks, wallet vs Cashfree errors, cron/vacation cutoff mismatches, or broken redirects."
        ),
    },
    {
        "name": "Operations Console Remaining Modules & Analytics",
        "focus": (
            "Inspect AdminOrdersViews, AdminCustomersSubscriptionsViews, AdminProductsViews, AdminMarketingBrandsViews, "
            "AdminGovernanceViews, and AdminCatalogWorkspace/StorefrontStudio. Look for white/unreadable buttons, yellow zero-alerts, "
            "raw UUIDs shown to ops staff, unpaginated tables, missing confirmations, or broken filters."
        ),
    },
    {
        "name": "Delivery Partner Portal & Mobile APK Parity",
        "focus": (
            "Inspect apps/web DeliveryPortal + apps/mobile screens vs latest features (smart pack grouping, society/flat selection, "
            "subscriptions, wallet, delivery runner flow). List real TypeScript/API mismatches, missing screens, or non-working flows."
        ),
    },
]


async def run_audit(scope):
    phase("1. Parallel Domain & API Audits")
    domain_audits = await parallel(
        AUDIT_DOMAINS,
        lambda d: agent(
            f"""Audit domain: {d['name']}
Web URL: {base_url}
API URL: {api_url}

Instructions:
{d['focus'].format(api_url=api_url, base_url=base_url)}

Rules:
- Read real files in the active workspace and optionally run safe read-only HTTP checks (curl.exe) on public endpoints.
- Report ONLY verified issues with exact file paths, line numbers/symbols, and observed behavior. Never invent issues or break working features.
- Also note what is ALREADY working well so fixes preserve existing behavior.
- You MUST call `finish` with the structured JSON result.""",
            schema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "working_well": {"type": "array", "items": {"type": "string"}},
                    "p0_bugs": {"type": "array", "items": {"type": "string"}},
                    "p1_ux_and_edge_cases": {"type": "array", "items": {"type": "string"}},
                    "target_files": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["domain", "working_well", "p0_bugs", "p1_ux_and_edge_cases", "target_files"],
            },
            role=d["name"],
            type_name="self",
            model="flash",
        ),
    )

    browser_report = None
    if include_browser:
        phase("2. Optional Live Browser Inspection (390x844 & 1440x900)")
        try:
            browser_report = await agent(
                f"""Open {base_url}/ at 390x844 and {base_url}/admin/login at 1440x900.
Inspect overflow, contrast, empty states, and console errors.
CRITICAL: Even if Chrome remote debugging (port 9222) fails to connect, you MUST call `finish` with connection details in `blocked_notes` instead of ending with plain text.""",
                schema={
                    "type": "object",
                    "properties": {
                        "blocked_notes": {"type": "string"},
                        "mobile_issues": {"type": "array", "items": {"type": "string"}},
                        "desktop_issues": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["blocked_notes", "mobile_issues", "desktop_issues"],
                },
                role="Browser Surface Check",
                type_name="browser",
            )
        except Exception as exc:
            browser_report = {"blocked_notes": f"Skipped browser pass: {exc}", "mobile_issues": [], "desktop_issues": []}

    phase("3. Synthesize Prioritized Feature-by-Feature Plan")
    synthesis = await agent(
        f"""Aggregate these verified audits into a safe, non-destructive feature-by-feature remediation roadmap.
Respect what is already working well, avoid unnecessary churn, and output crisp actionable fix batches ordered P0 -> P1.

Domain Audits: {domain_audits}
Browser Notes: {browser_report}

You MUST call `finish`.""",
        schema={
            "type": "object",
            "properties": {
                "executive_summary": {"type": "string"},
                "verified_good_areas": {"type": "array", "items": {"type": "string"}},
                "p0_fix_batches": {"type": "array", "items": {"type": "string"}},
                "p1_polish_batches": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["executive_summary", "verified_good_areas", "p0_fix_batches", "p1_polish_batches"],
        },
        role="Audit Synthesizer",
        type_name="self",
        model="flash",
    )

    log("Tokens used:", tokens_used(scope))
    return {"domain_audits": domain_audits, "browser": browser_report, "synthesis": synthesis}


report = await with_budget(
    run_audit,
    max_tokens=max_tokens,
    max_agents=8,
    max_seconds=600,
)
print(report["synthesis"]["executive_summary"])
print("\nWORKING WELL:")
for g in report["synthesis"]["verified_good_areas"]:
    print("+", g)
print("\nP0 FIX BATCHES:")
for p in report["synthesis"]["p0_fix_batches"]:
    print("-", p)
print("\nP1 POLISH BATCHES:")
for p in report["synthesis"]["p1_polish_batches"]:
    print("-", p)
