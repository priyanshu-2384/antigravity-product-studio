"""
Antigravity Product Studio — Parallel Visual & E2E Audit Workflow
Replaces taking manual screenshots and uploading them to external chatbots.
Inspects customer mobile/desktop routes, admin console routes, and codebase
consistency in parallel, outputting prioritized P0/P1/P2 developer fix prompts.

Args:
  base_url (str): Deployed or localhost base URL (e.g. "https://www.societyfarms.in")
  routes (list[dict], optional): Custom [{"name": "...", "path": "...", "viewport": "390x844"}]
  max_tokens (int, optional): Budget cap (default 350000)
"""

base_url = (args.get("base_url") or "https://www.societyfarms.in").rstrip("/")
max_tokens = int(args.get("max_tokens") or 350_000)

default_routes = [
    {"name": "Customer Home (Mobile 390px)", "path": "/", "viewport": "390x844"},
    {"name": "Customer Search & Categories (Mobile 390px)", "path": "/search", "viewport": "390x844"},
    {"name": "Customer Subscriptions & Account (Mobile 390px)", "path": "/subscriptions", "viewport": "390x844"},
    {"name": "Admin Operations Login / Portal (Desktop 1440px)", "path": "/admin/login", "viewport": "1440x900"},
    {"name": "Delivery Partner Login / Portal (Mobile 390px)", "path": "/delivery/login", "viewport": "390x844"},
]
routes = args.get("routes") or default_routes


async def run_audit(scope):
    phase("1. Parallel Browser Surface Audits")

    route_audits = await parallel(
        routes,
        lambda r: agent(
            f"""Open {base_url}{r['path']} at viewport {r['viewport']}.
Inspect rendered UI thoroughly for:
1. Layout overflow, clipped text, overlapping sticky bars, broken images, unreadable contrast (e.g. white text on white buttons).
2. Empty categories/sections or dummy placeholder text visible to real users.
3. Failed network calls, HTTP 4xx/5xx responses, or slow/blocking renders.
4. Mobile usability (touch target sizes, horizontal scroll check) vs Blinkit/Shopify benchmark quality.

Return crisp factual issues only (never guess unvisited clicks).""",
            schema={
                "type": "object",
                "properties": {
                    "surface": {"type": "string"},
                    "url": {"type": "string"},
                    "http_status_notes": {"type": "string"},
                    "p0_blockers": {"type": "array", "items": {"type": "string"}},
                    "p1_ux_polish": {"type": "array", "items": {"type": "string"}},
                    "passed_checks": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["surface", "url", "p0_blockers", "p1_ux_polish", "passed_checks"],
            },
            role=f"Audit {r['name']}",
            type_name="browser",
        ),
    )

    phase("2. Synthesize Prioritized Fix Prompts")
    synthesis = await agent(
        f"""Aggregate these live browser audit findings into a single prioritized Product Upgrade & Fix Report (P0 Blockers -> P1 UX Polish -> Concrete Developer Prompt per issue).
Audit outputs: {route_audits}""",
        schema={
            "type": "object",
            "properties": {
                "executive_summary": {"type": "string"},
                "p0_fix_prompts": {"type": "array", "items": {"type": "string"}},
                "p1_fix_prompts": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["executive_summary", "p0_fix_prompts", "p1_fix_prompts"],
        },
        role="Audit Synthesizer",
        type_name="self",
        model="flash",
    )

    log("Tokens used:", tokens_used(scope))
    return {"route_audits": route_audits, "synthesis": synthesis}


report = await with_budget(
    run_audit,
    max_tokens=max_tokens,
    max_agents=8,
    max_seconds=600,
)
print(report["synthesis"]["executive_summary"])
print("\nP0 Fix Prompts:")
for p in report["synthesis"]["p0_fix_prompts"]:
    print("-", p)
print("\nP1 UX Prompts:")
for p in report["synthesis"]["p1_fix_prompts"]:
    print("-", p)
