"""
Antigravity Product Studio — Feature Autopilot Workflow
Usage via Antigravity `run_workflow` tool:
  ScriptPath: ".../workflows/feature_autopilot.py"
  Args:
    goal (str): Short founder direction or operator feedback (required)
    live_url (str, optional): Live or local URL to visually inspect (e.g. "https://www.societyfarms.in")
    domain (str, optional): Product domain hint (e.g. "quick-commerce grocery & operations ERP")
    execute (bool, optional): Set true to implement & verify after generating the spec (default false)
    max_tokens (int, optional): Total token cap across workflow agents (default 450000)
"""

goal = (args.get("goal") or "").strip()
if not goal:
    raise ValueError("Args['goal'] is required (provide a short direction or operator issue).")

live_url = (args.get("live_url") or "").strip()
domain = (args.get("domain") or "consumer web/mobile storefront + operations console").strip()
execute = bool(args.get("execute", False))
max_tokens = int(args.get("max_tokens") or 5_000_000)


async def run_autopilot(scope):
    phase("1. Intent Decoding & Competitor Benchmarking")
    roles = ["Customer (390px Mobile + APK)", "Operations / Catalog Staff", "Delivery & Admin / Finance"]

    intent_task = agent(
        f"""Decode this product direction into concrete functional, UX, and data requirements across roles {roles}:
Direction: "{goal}"
Domain: {domain}

Return JSON with:
- summary: concise restatement of true founder/operator intent
- actors: list of objects {{role, job_to_be_done, pain_points, acceptance_criteria}}
- edge_cases: list of scale, permission, timezone, and empty-state risks to prevent""",
        schema={
            "type": "object",
            "properties": {
                "summary": {"type": "string"},
                "actors": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "role": {"type": "string"},
                            "job_to_be_done": {"type": "string"},
                            "pain_points": {"type": "array", "items": {"type": "string"}},
                            "acceptance_criteria": {"type": "array", "items": {"type": "string"}},
                        },
                        "required": ["role", "job_to_be_done", "acceptance_criteria"],
                    },
                },
                "edge_cases": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["summary", "actors", "edge_cases"],
        },
        role="Intent Decoder",
        type_name="self",
        model="flash",
    )

    benchmark_task = agent(
        f"""Research 2-3 leading products for: "{goal}" in domain "{domain}" using search_web.
Identify concrete UX and workflow patterns that separate enterprise products from basic CRUD forms.
Return JSON with:
- reference_products: list of competitor names studied
- must_add: missing essentials expected by users
- must_improve: interactions, speed, or clarity upgrades
- must_remove: clutter, dummy patterns, or confusing developer labels""",
        schema={
            "type": "object",
            "properties": {
                "reference_products": {"type": "array", "items": {"type": "string"}},
                "must_add": {"type": "array", "items": {"type": "string"}},
                "must_improve": {"type": "array", "items": {"type": "string"}},
                "must_remove": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["reference_products", "must_add", "must_improve", "must_remove"],
        },
        role="Competitor Benchmarker",
        type_name="self",
        model="flash",
    )

    codebase_task = agent(
        f"""Inspect the active workspace for existing files, DB migrations, shared helpers, backend services/controllers, and frontend/mobile views related to: "{goal}".
Report exact file paths, existing API endpoints, schema gaps, and CSS/state pitfalls (no guessing).""",
        schema={
            "type": "object",
            "properties": {
                "relevant_files": {"type": "array", "items": {"type": "string"}},
                "existing_behavior": {"type": "string"},
                "gaps_and_risks": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["relevant_files", "existing_behavior", "gaps_and_risks"],
        },
        role="Codebase & DB Auditor",
        type_name="research",
        model="flash",
    )

    visual_findings = None
    if live_url:
        visual_task = agent(
            f"""Open {live_url} in the browser and inspect flows related to: "{goal}".
Check BOTH mobile viewport (390x844) and desktop viewport (1440x900).
Report concrete layout glitches, horizontal overflow, unreadable button states, broken images, empty-category dead ends, or console errors.
CRITICAL: Even if Chrome remote debugging (port 9222) fails, ALWAYS call `finish` recording the connection error in `console_or_network_errors`.""",
            schema={
                "type": "object",
                "properties": {
                    "mobile_issues": {"type": "array", "items": {"type": "string"}},
                    "desktop_issues": {"type": "array", "items": {"type": "string"}},
                    "console_or_network_errors": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["mobile_issues", "desktop_issues", "console_or_network_errors"],
            },
            role="Visual & Mobile Inspector",
            type_name="browser",
        )
        intent_res, bench_res, code_res = await parallel(
            [intent_task, benchmark_task, codebase_task],
            lambda t: t,
        )
        try:
            visual_findings = await visual_task
        except Exception as exc:
            visual_findings = {
                "mobile_issues": [],
                "desktop_issues": [],
                "console_or_network_errors": [f"Browser pass unavailable: {exc}"],
            }
    else:
        intent_res, bench_res, code_res = await parallel(
            [intent_task, benchmark_task, codebase_task],
            lambda t: t,
        )

    phase("2. Internal Prompt & Spec Synthesis (Zero-External-LLM Architect)")
    spec = await agent(
        f"""Synthesize a crisp, unambiguous Developer Implementation Prompt & Acceptance Spec from these verified findings.
Goal: {goal}
Intent Analysis: {intent_res}
Competitor Benchmarks: {bench_res}
Codebase Audit: {code_res}
Visual Audit: {visual_findings}

Enforce these invariants:
- Single shared source of truth for validation, calculations, formatting, and IST/timezone rules
- Idempotent SQL migrations + graceful backend fallback (42P01/42703/42883)
- Bulk POST batching for multi-row actions, never long GET query params
- Explicit CSS states on interactive controls + neutral zero-state KPI/alerts
- Zero dummy data; preserve existing customer/order foreign keys

Return JSON with exact build steps, files to create/edit, and verifiable test cases.""",
        schema={
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "spec_markdown": {"type": "string"},
                "target_files": {"type": "array", "items": {"type": "string"}},
                "acceptance_checks": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["title", "spec_markdown", "target_files", "acceptance_checks"],
        },
        role="Prompt & Spec Architect",
        type_name="self",
    )

    execution_result = None
    verification_result = None

    if execute:
        phase("3. Full-Stack Implementation & Pre-Report Verification")
        execution_result = await agent(
            f"""Implement this specification completely in the active workspace without leaving partial stubs:

{spec['spec_markdown']}

Target files: {spec['target_files']}

After coding, run all relevant workspace builds and test suites (matching Windows PowerShell 5.1 syntax cleanly). Report modified files, exact test counts, and any SQL migration requiring Supabase execution.""",
            schema={
                "type": "object",
                "properties": {
                    "modified_files": {"type": "array", "items": {"type": "string"}},
                    "checks_passed": {"type": "array", "items": {"type": "string"}},
                    "migrations_to_run": {"type": "array", "items": {"type": "string"}},
                    "notes": {"type": "string"},
                },
                "required": ["modified_files", "checks_passed", "notes"],
            },
            role="Enterprise Builder",
            type_name="self",
        )

        verification_result = await agent(
            f"""Verify acceptance criteria {spec['acceptance_checks']} and report only directly observed results from files and test runs:
Execution summary: {execution_result}""",
            schema={
                "type": "object",
                "properties": {
                    "verified": {"type": "boolean"},
                    "gaps_found": {"type": "array", "items": {"type": "string"}},
                    "summary": {"type": "string"},
                },
                "required": ["verified", "gaps_found", "summary"],
            },
            role="E2E Acceptance Verifier",
            type_name="self",
            model="flash",
        )

    log("Tokens used:", tokens_used(scope))
    return {
        "intent": intent_res,
        "benchmarks": bench_res,
        "codebase": code_res,
        "visual": visual_findings,
        "spec": spec,
        "execution": execution_result,
        "verification": verification_result,
    }


result = await with_budget(
    run_autopilot,
    max_tokens=max_tokens,
    max_agents=8,
    max_seconds=900,
)
print(result["spec"]["title"])
print("\n=== DEVELOPER SPEC PROMPT ===\n")
print(result["spec"]["spec_markdown"])
if result["verification"]:
    print("\n=== VERIFICATION ===\n")
    print(result["verification"])
