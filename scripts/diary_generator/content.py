from __future__ import annotations

from datetime import date, timedelta

from .models import DailyEntry, ProjectConfig, ProjectPhase, WeekBlueprint, WeeklySummary


WEEK_BLUEPRINTS: list[WeekBlueprint] = [
    WeekBlueprint(
        focus="Requirement discovery and framework analysis",
        modules=["inventory domain glossary", "framework reuse assessment", "environment checklist"],
        achievements=[
            "Mapped reusable viewer concepts from the legacy repository",
            "Documented missing generation capabilities needed for the new project",
            "Created a shared glossary for products, stock, orders, and warehouse terms",
        ],
        challenge="Business notes used inconsistent terms for reserved stock and available stock.",
        resolution="Defined canonical stock states as available, allocated, damaged, and on-hold before modeling the database.",
        learning="A shared business vocabulary prevents avoidable schema churn later in the project.",
        technologies=["Markdown", "Git", "Postman", "Draw.io", "VS Code"],
    ),
    WeekBlueprint(
        focus="Architecture design and data modeling",
        modules=["product master schema", "warehouse model", "order state model"],
        achievements=[
            "Drafted the ERD for products, stock, customers, and orders",
            "Separated catalog data from operational inventory data",
            "Outlined service boundaries for catalog, inventory, and order flows",
        ],
        challenge="Several product attributes overlapped between the catalog view and warehouse requirements.",
        resolution="Split sellable product metadata from inventory-specific operational fields to keep the model cleaner.",
        learning="Separating read-focused catalog data from stock data helps systems scale more predictably.",
        technologies=["PostgreSQL", "DBML", "FastAPI", "SQLAlchemy", "Docker"],
    ),
    WeekBlueprint(
        focus="Environment setup and backend foundation",
        modules=["local services", "base FastAPI project", "migration workflow"],
        achievements=[
            "Set up the local API, database, and migration tooling",
            "Created the base module layout for services, routers, and schemas",
            "Seeded sample catalog and stock data for realistic testing",
        ],
        challenge="Sample data imports failed because date and currency values were formatted inconsistently.",
        resolution="Added shared parsing helpers and stricter seed validation before loading fixture data.",
        learning="Reliable seed data makes development, demos, and debugging much faster.",
        technologies=["FastAPI", "PostgreSQL", "Alembic", "Docker", "Python"],
    ),
    WeekBlueprint(
        focus="Product master management",
        modules=["product CRUD", "category hierarchy", "SKU rules"],
        achievements=[
            "Implemented product create, update, and archive flows",
            "Added category and brand relationships to product records",
            "Enforced SKU uniqueness and format validation",
        ],
        challenge="Duplicate SKU proposals appeared when archived items were edited and reactivated.",
        resolution="Extended uniqueness checks to include soft-deleted records and item reactivation flows.",
        learning="Identifiers need lifecycle-aware rules, not just a single database constraint.",
        technologies=["FastAPI", "SQLAlchemy", "Pydantic", "PostgreSQL", "Pytest"],
    ),
    WeekBlueprint(
        focus="Warehouse and stock foundation",
        modules=["warehouse tables", "stock ledger", "batch tracking"],
        achievements=[
            "Implemented warehouse master data and storage locations",
            "Created an auditable stock movement ledger",
            "Introduced batch and expiry handling for selected inventory",
        ],
        challenge="Manual stock adjustments could bypass batch tracking and create audit gaps.",
        resolution="Moved all quantity changes through a single stock movement service with batch awareness.",
        learning="Centralized inventory mutations are essential for auditability and supportability.",
        technologies=["PostgreSQL", "FastAPI", "SQLAlchemy", "Pytest", "Docker"],
    ),
    WeekBlueprint(
        focus="Inventory APIs and low-stock alerts",
        modules=["stock adjustment APIs", "low-stock alerts", "reconciliation tools"],
        achievements=[
            "Delivered stock adjustment and stock lookup endpoints",
            "Added threshold evaluation for low-stock alerts",
            "Prepared reconciliation queries for inventory reviews",
        ],
        challenge="Low-stock alerts fired too often during bulk imports and temporary stock corrections.",
        resolution="Deferred alert evaluation until batch processing completed and introduced simple debounce logic.",
        learning="In event-driven systems, timing can be as important as the business rule itself.",
        technologies=["FastAPI", "Redis", "Celery", "PostgreSQL", "Postman"],
    ),
    WeekBlueprint(
        focus="Catalog and pricing services",
        modules=["catalog publish flow", "pricing rules", "search filters"],
        achievements=[
            "Built catalog publication states for draft, review, and live products",
            "Added pricing validation rules for base price, discount, and effective dates",
            "Implemented initial product filtering endpoints for search pages",
        ],
        challenge="Catalog responses became noisy when draft, archived, and live records were mixed in the same query.",
        resolution="Added status-aware filters and safe default scopes for public-facing catalog endpoints.",
        learning="Public APIs should default to the safest business view instead of the broadest data set.",
        technologies=["FastAPI", "PostgreSQL", "Pydantic", "Pytest", "OpenAPI"],
    ),
    WeekBlueprint(
        focus="Order intake and customer workflows",
        modules=["order creation service", "customer profile model", "payment status mapping"],
        achievements=[
            "Implemented order creation and order state progression",
            "Linked orders with customer profiles, addresses, and contact history",
            "Mapped payment checkpoints used by operations and support teams",
        ],
        challenge="Order totals diverged when discounts and shipping costs were recalculated in multiple places.",
        resolution="Centralized total calculation inside a single pricing service used by all order flows.",
        learning="Financial calculations need one source of truth to avoid silent data drift.",
        technologies=["FastAPI", "PostgreSQL", "Pydantic", "Pytest", "Postman"],
    ),
    WeekBlueprint(
        focus="Fulfillment and shipment processing",
        modules=["pick-pack-ship flow", "shipment records", "return intake"],
        achievements=[
            "Designed guarded fulfillment status transitions",
            "Added shipment tracking entities and carrier metadata",
            "Started return intake handling with reason codes and item checks",
        ],
        challenge="Shipment updates could accidentally move orders backward to an earlier workflow state.",
        resolution="Protected state transitions with explicit rules and validation around allowed next states.",
        learning="Workflow systems need guardrails against invalid transitions, not just status labels.",
        technologies=["FastAPI", "PostgreSQL", "Redis", "Pytest", "Docker"],
    ),
    WeekBlueprint(
        focus="Reporting and sales analytics foundation",
        modules=["sales dashboard queries", "stock valuation reports", "daily metrics aggregation"],
        achievements=[
            "Prepared sales and inventory reporting endpoints",
            "Added aggregation jobs for daily business metrics",
            "Validated metric definitions with realistic sample data",
        ],
        challenge="Reporting queries became slow once warehouse, stock, and order joins were combined.",
        resolution="Added covering indexes and simplified aggregation windows for the highest-traffic reports.",
        learning="Operational reporting must be designed with query cost in mind from the start.",
        technologies=["PostgreSQL", "SQLAlchemy", "FastAPI", "Pandas", "Pytest"],
    ),
    WeekBlueprint(
        focus="Shopify product synchronization",
        modules=["Shopify product mapper", "sync jobs", "catalog diff tracking"],
        achievements=[
            "Mapped internal product records to Shopify product payloads",
            "Created outbound sync job structure for catalog publishing",
            "Tracked changed fields before pushing updates to storefront systems",
        ],
        challenge="Shopify variant options did not align cleanly with the internal SKU structure.",
        resolution="Introduced a mapper layer that separates storefront variants from warehouse SKU rules.",
        learning="Integration layers should translate between domains instead of leaking one domain into another.",
        technologies=["Shopify Admin API", "FastAPI", "Redis", "Celery", "Postman"],
    ),
    WeekBlueprint(
        focus="Shopify order sync and webhook handling",
        modules=["webhook authentication", "order import pipeline", "inventory reservation updates"],
        achievements=[
            "Implemented Shopify webhook verification and routing",
            "Imported external orders into the local order processing pipeline",
            "Updated stock reservations when synced orders were accepted",
        ],
        challenge="Duplicate webhook deliveries triggered repeated order imports during retry scenarios.",
        resolution="Added idempotency keys, event logging, and duplicate detection before creating orders.",
        learning="Webhook systems must assume retries and duplicates as a normal operating condition.",
        technologies=["Shopify Admin API", "FastAPI", "Redis", "PostgreSQL", "Pytest"],
    ),
    WeekBlueprint(
        focus="NetSuite master data integration",
        modules=["item mapping", "customer sync", "reference table translation"],
        achievements=[
            "Mapped internal catalog fields to NetSuite item records",
            "Prepared outbound customer payloads for ERP synchronization",
            "Created translation tables for tax codes, units, and reference values",
        ],
        challenge="NetSuite reference codes did not match the labels used in the product catalog.",
        resolution="Stored external reference mappings in dedicated lookup tables and validated them during export.",
        learning="ERP integrations usually depend more on clean reference data than on the API calls themselves.",
        technologies=["NetSuite REST API", "FastAPI", "PostgreSQL", "Postman", "Pytest"],
    ),
    WeekBlueprint(
        focus="Inventory reconciliation and sync robustness",
        modules=["delta sync jobs", "reconciliation reports", "conflict review flow"],
        achievements=[
            "Built delta-based stock synchronization jobs",
            "Added mismatch reports for stock reconciliation reviews",
            "Defined conflict review states for operations users",
        ],
        challenge="Simultaneous local edits and remote sync updates could produce stale quantities.",
        resolution="Added version checks and conflict flags before remote values were allowed to overwrite local changes.",
        learning="Synchronization is safer when conflicts are surfaced instead of silently overwritten.",
        technologies=["Redis", "Celery", "PostgreSQL", "FastAPI", "Pandas"],
    ),
    WeekBlueprint(
        focus="Observability and failure recovery",
        modules=["retry policies", "structured logging", "sync monitoring"],
        achievements=[
            "Added retry handling for recoverable integration failures",
            "Improved structured logs for sync events and API requests",
            "Created monitoring queries for stuck jobs and webhook failures",
        ],
        challenge="Support investigation was slow because logs lacked shared correlation identifiers.",
        resolution="Attached correlation ids across API requests, background jobs, and webhook handlers.",
        learning="Good observability reduces both debugging time and business downtime.",
        technologies=["FastAPI", "Redis", "Celery", "Grafana", "PostgreSQL"],
    ),
    WeekBlueprint(
        focus="Regression hardening and edge-case fixes",
        modules=["test suite expansion", "validation review", "bug cleanup"],
        achievements=[
            "Expanded unit and integration coverage around inventory and order flows",
            "Closed edge cases for null fields and invalid status transitions",
            "Reviewed validation rules across modules and integrations",
        ],
        challenge="Some regression tests were flaky because shared fixtures leaked state between cases.",
        resolution="Isolated test data per case and reset job state between test runs.",
        learning="Flaky tests are a product risk, not just a developer inconvenience.",
        technologies=["Pytest", "FastAPI", "PostgreSQL", "Docker", "GitHub Actions"],
    ),
    WeekBlueprint(
        focus="Performance tuning and production readiness",
        modules=["query tuning", "caching strategy", "deployment checklist"],
        achievements=[
            "Optimized slow inventory and reporting queries",
            "Added lightweight caching for high-read catalog endpoints",
            "Drafted deployment, rollback, and smoke-test checklists",
        ],
        challenge="Inventory summary endpoints slowed down under repeated dashboard refreshes.",
        resolution="Introduced cached summary responses with explicit invalidation after stock mutations.",
        learning="Performance work is strongest when tied to a measured user workflow.",
        technologies=["PostgreSQL", "Redis", "FastAPI", "Pytest", "Grafana"],
    ),
    WeekBlueprint(
        focus="User acceptance testing and operational handoff",
        modules=["UAT fixes", "support runbooks", "monitoring review"],
        achievements=[
            "Closed UAT feedback across catalog, order, and sync flows",
            "Updated support runbooks and recovery notes",
            "Reviewed alert thresholds against expected production traffic",
        ],
        challenge="Some UAT issues were difficult to reproduce because tester journeys mixed multiple user roles.",
        resolution="Created scenario-based scripts for admin, warehouse, and support roles before rerunning UAT.",
        learning="UAT becomes much more effective when the scenarios match real user roles.",
        technologies=["Postman", "Pytest", "Grafana", "Markdown", "FastAPI"],
    ),
    WeekBlueprint(
        focus="Documentation, stabilization, and final enhancements",
        modules=["API reference updates", "release documentation", "post-launch planning"],
        achievements=[
            "Finalized API and deployment documentation",
            "Stabilized remaining warning paths and smoke-test issues",
            "Organized the next-release backlog for post-launch improvements",
        ],
        challenge="Non-critical warning logs created noise during final release verification.",
        resolution="Reduced log noise by reclassifying expected events and tightening alert thresholds.",
        learning="Final stabilization is mostly about clarity and predictability, not just shipping more code.",
        technologies=["OpenAPI", "Markdown", "FastAPI", "Grafana", "Git"],
    ),
]


ISSUE_LIBRARY: dict[str, list[str]] = {
    "Project Understanding": [
        "Requirement notes still mixed business language and technical language while defining {module_a}.",
        "A few sample payloads were missing required fields, which made the first contract draft for {module_b} incomplete.",
        "Legacy assumptions from the earlier report project did not fit the workflow expected for {module_c}.",
    ],
    "Core Development": [
        "A validation path allowed incomplete data to slip through while updating {module_a}.",
        "The first migration draft was stricter than the sample records already stored for {module_b}.",
        "A state transition bug allowed {module_a} and {module_c} to drift out of sync in one edge case.",
    ],
    "Integration Development": [
        "External payloads did not map one-to-one with the internal model, especially around {module_a}.",
        "Webhook retries produced duplicate processing when the same event was delivered more than once for {module_b}.",
        "A sync job occasionally read stale data when local edits and remote changes overlapped for {module_c}.",
    ],
    "Testing & Optimization": [
        "Regression coverage exposed a null-handling gap in {module_a}.",
        "A reporting path slowed down once filters started combining {module_b} with historical records.",
        "Debugging took longer because logs around {module_c} lacked enough context to correlate requests and jobs.",
    ],
    "Finalization": [
        "A final smoke test revealed inconsistent wording in one failure path for {module_a}.",
        "Support notes were still missing one recovery branch tied to {module_b}.",
        "Non-critical warnings around {module_c} created noise during release verification.",
    ],
}


SOLUTION_LIBRARY: dict[str, list[str]] = {
    "Project Understanding": [
        "Clarified the business rule with a short domain note and updated the working glossary before continuing implementation planning.",
        "Captured the missing fields in the draft contract and aligned the sample payload structure with the expected API behavior.",
        "Separated reusable viewer behavior from project-specific assumptions so the new generator could evolve independently.",
    ],
    "Core Development": [
        "Added stricter schema validation, service-layer guards, and regression coverage before reopening the endpoint for testing.",
        "Adjusted the migration and backfilled sample records so both the schema and fixtures respected the same rules.",
        "Moved the rule into a shared service method so all write paths enforce the same business constraint.",
    ],
    "Integration Development": [
        "Introduced a mapper layer that converts external payloads into the internal domain model before validation runs.",
        "Stored idempotency keys and event history so repeated deliveries can be ignored safely.",
        "Added version checks and retry-safe processing so sync logic does not silently overwrite newer local data.",
    ],
    "Testing & Optimization": [
        "Closed the edge case with a focused fix and added a regression test to prevent the same behavior from returning.",
        "Reviewed the query plan, added indexing or caching where needed, and reran the slow path with realistic filters.",
        "Expanded structured logging so requests, jobs, and failures can be tied together during investigations.",
    ],
    "Finalization": [
        "Standardized the error message and documented the expected user-facing behavior for support and QA.",
        "Updated the runbook with the missing recovery steps and verified it during a short smoke test.",
        "Reduced alert noise by reclassifying expected warnings and tightening the monitoring thresholds.",
    ],
}


LEARNING_LIBRARY: dict[str, list[str]] = {
    "Project Understanding": [
        "Early analysis work pays off because naming and scope decisions shape every later technical choice.",
        "Developers save time when they turn fuzzy requirements into explicit rules before writing tables or endpoints.",
        "Reviewing legacy code is useful, but only after separating reusable ideas from project-specific assumptions.",
    ],
    "Core Development": [
        "Thin API layers and stronger service layers make inventory rules easier to reuse and test.",
        "Database constraints are helpful, but production-grade systems also need application-level protection.",
        "Audit-heavy domains benefit from centralizing all data mutations into a smaller number of trusted paths.",
    ],
    "Integration Development": [
        "External systems should be treated as separate domains with translation layers instead of direct field copying.",
        "Background jobs need idempotency and visibility because network retries are normal in real integrations.",
        "Conflict handling is a product feature, not just a technical detail, when multiple systems edit the same data.",
    ],
    "Testing & Optimization": [
        "Performance debugging works best when tied to a real workflow, not just synthetic benchmarks.",
        "Regression suites are only trustworthy when fixtures are isolated and deterministic.",
        "Operational visibility is part of feature completeness for business-critical systems.",
    ],
    "Finalization": [
        "The last stage of a project often improves reliability more through clarity than through new feature work.",
        "Good documentation is a real engineering deliverable because it lowers support risk after release.",
        "Release readiness depends on predictable behavior, understandable alerts, and clean handoff notes.",
    ],
}


def generate_entries(config: ProjectConfig) -> list[DailyEntry]:
    entries: list[DailyEntry] = []
    current = config.start_date
    day_index = 0

    while current <= config.end_date:
        week_number = ((current - config.start_date).days // 7) + 1
        phase = resolve_phase(config.phases, week_number)
        blueprint = WEEK_BLUEPRINTS[week_number - 1]
        entries.append(build_daily_entry(config, blueprint, current, week_number, phase, day_index))
        current += timedelta(days=1)
        day_index += 1

    return entries


def resolve_phase(phases: list[ProjectPhase], week_number: int) -> ProjectPhase:
    for phase in phases:
        if phase.week_start <= week_number <= phase.week_end:
            return phase
    raise ValueError(f"No phase found for week {week_number}")


def build_daily_entry(
    config: ProjectConfig,
    blueprint: WeekBlueprint,
    current: date,
    week_number: int,
    phase: ProjectPhase,
    day_index: int,
) -> DailyEntry:
    tasks = build_tasks(phase.name, blueprint, current, day_index)
    technologies = build_technologies(config.technology_stack, blueprint.technologies, day_index)
    issue = compose_sentence(ISSUE_LIBRARY[phase.name], blueprint, day_index)
    solution = compose_sentence(SOLUTION_LIBRARY[phase.name], blueprint, day_index + 1)
    learning = LEARNING_LIBRARY[phase.name][day_index % len(LEARNING_LIBRARY[phase.name])]
    time_spent_hours = select_time_spent(current, day_index)

    return DailyEntry(
        entry_date=current,
        week_number=week_number,
        phase=phase.name,
        focus=blueprint.focus,
        tasks=tasks,
        technologies=technologies,
        issue=issue,
        solution=solution,
        learning=learning,
        time_spent_hours=time_spent_hours,
    )


def build_tasks(
    phase_name: str,
    blueprint: WeekBlueprint,
    current: date,
    day_index: int,
) -> list[str]:
    module_a, module_b, module_c = blueprint.modules
    weekday_name = current.strftime("%A")
    weekend = current.weekday() >= 5
    slot = day_index % 4

    if weekend:
        return [
            f"Reviewed the week's work on {module_a} and {module_b}, then captured follow-up notes for the next implementation cycle.",
            f"Ran light validation scenarios for {module_c} using seeded data so open issues were easier to reproduce later.",
            f"Updated personal development notes with lessons from {blueprint.focus.lower()} and prepared the next task list for {weekday_name}.",
        ]

    if phase_name == "Project Understanding":
        task_sets = [
            [
                f"Reviewed project notes and translated the business expectations for {module_a} into developer-friendly acceptance criteria.",
                f"Compared the legacy repository structure with the new project scope to identify reusable patterns for {module_b}.",
                f"Documented open questions about {module_c} so later architecture work would not rely on guesswork.",
            ],
            [
                f"Drafted entity relationships for {module_a}, {module_b}, and surrounding inventory flows using lightweight design notes.",
                f"Listed required fields, lifecycle states, and validation rules that should exist before implementation begins for {module_b}.",
                f"Discussed how the planned modules should be separated so service boundaries stay clear as the system grows.",
            ],
            [
                f"Set up local tooling and sample data needed to explore {module_a} without depending on production-like systems.",
                f"Prepared a small API and database checklist for {module_b} so the first development sprint starts with fewer blockers.",
                f"Verified that the early assumptions around {module_c} were consistent across notes, draft flows, and sample data.",
            ],
            [
                f"Reviewed earlier analysis notes and refined the scope for {module_a} based on what looked essential for the first release.",
                f"Captured architecture decisions for {module_b}, especially where inventory, catalog, and order responsibilities should split.",
                f"Summarized the week's findings into a practical developer plan focused on {module_c} and related dependencies.",
            ],
        ]
        return task_sets[slot]

    if phase_name == "Core Development":
        task_sets = [
            [
                f"Implemented the service and persistence flow for {module_a}, including request validation and cleaner error responses.",
                f"Added database changes to support {module_b} and checked that seeded records still behaved correctly after the update.",
                f"Verified happy-path and edge-path behavior for {module_c} with manual API tests before handing the code over for review.",
            ],
            [
                f"Refined business rules for {module_a} so invalid transitions are blocked before data is written to the database.",
                f"Connected {module_b} logic to shared service helpers to keep API routes thin and easier to maintain.",
                f"Updated example request and response payloads for {module_c} so QA and future integration work can reuse them.",
            ],
            [
                f"Wrote unit and integration tests around {module_a} and added regression cases for scenarios discovered during manual checks.",
                f"Fixed defects found while exercising {module_b} with realistic inventory and order data combinations.",
                f"Reviewed duplicated logic touching {module_c} and simplified helper methods before the next code review round.",
            ],
            [
                f"Followed up on code review feedback around {module_a} and tightened naming, validation, and exception handling.",
                f"Ran a small end-to-end workflow spanning {module_b} to confirm that downstream modules still receive the expected data shape.",
                f"Updated internal notes so the implementation details for {module_c} are understandable for the next developer touching the module.",
            ],
        ]
        return task_sets[slot]

    if phase_name == "Integration Development":
        task_sets = [
            [
                f"Mapped internal data for {module_a} into the external payload structure required by the current integration target.",
                f"Implemented or refined background job handling around {module_b} so sync steps remain retry-safe.",
                f"Captured event samples and validation notes for {module_c} to support future debugging of integration issues.",
            ],
            [
                f"Built webhook or polling logic related to {module_a} and verified that signatures, metadata, and timestamps are handled consistently.",
                f"Added translation rules for {module_b} so external values are normalized before they reach core services.",
                f"Reviewed failure paths for {module_c} and improved how integration errors are recorded for support investigation.",
            ],
            [
                f"Tested sync scenarios for {module_a}, including retries, out-of-order events, and partial failure conditions.",
                f"Fixed mapping gaps discovered while importing or exporting {module_b} across systems.",
                f"Expanded logging around {module_c} so duplicated events and reconciliation issues are easier to trace later.",
            ],
            [
                f"Compared local and external records for {module_a} to confirm that field ownership rules remain clear.",
                f"Refined conflict handling around {module_b} so newer data is not silently overwritten during background sync jobs.",
                f"Documented the troubleshooting steps for {module_c} to make production support smoother after release.",
            ],
        ]
        return task_sets[slot]

    if phase_name == "Testing & Optimization":
        task_sets = [
            [
                f"Expanded regression coverage around {module_a} and reran the suite after recent fixes landed.",
                f"Investigated slow paths touching {module_b} and reviewed query or cache behavior using realistic workflow data.",
                f"Captured production-readiness notes for {module_c}, including monitoring expectations and fallback behavior.",
            ],
            [
                f"Triaged defects reported during testing for {module_a} and grouped them by severity, reproducibility, and release risk.",
                f"Applied targeted fixes to {module_b} and added tests so the same issue does not resurface quietly later.",
                f"Reviewed logs and metrics around {module_c} to confirm the latest changes improved system behavior instead of hiding symptoms.",
            ],
            [
                f"Validated edge cases for {module_a}, especially null values, invalid states, and concurrent update scenarios.",
                f"Optimized the most expensive path related to {module_b} and measured the improvement against the previous baseline.",
                f"Updated deployment and smoke-test notes for {module_c} so release steps stay predictable under time pressure.",
            ],
            [
                f"Reran end-to-end flows that depend on {module_a} to confirm fixes did not break adjacent modules.",
                f"Cleaned up technical debt around {module_b} where small refactors noticeably improved readability and maintenance cost.",
                f"Prepared release verification notes for {module_c} and flagged any remaining non-blocking issues for follow-up.",
            ],
        ]
        return task_sets[slot]

    task_sets = [
        [
            f"Finalized documentation and implementation notes for {module_a} so future maintenance starts with clearer context.",
            f"Reviewed remaining warning paths in {module_b} and confirmed that only expected, low-risk cases still appear.",
            "Prepared handoff notes, known limitations, and next-step items for the post-release backlog.",
        ],
        [
            f"Ran final smoke tests across workflows touching {module_a} and recorded the release confidence level for each scenario.",
            f"Polished API descriptions, examples, and release notes related to {module_b}.",
            "Organized the post-launch backlog so enhancement priorities were clearly separated from immediate support items.",
        ],
        [
            f"Applied small cleanup fixes around {module_a} that improved consistency without changing core behavior late in the release cycle.",
            f"Checked support-facing documentation for {module_b} so recovery steps remain easy to follow during incidents.",
            "Reviewed open technical debt and tagged what should move into the next planned iteration.",
        ],
        [
            f"Revalidated release assumptions for {module_a} with the latest environment notes and final test evidence.",
            f"Trimmed noisy logs and monitoring rules associated with {module_b} to keep alerting focused on actionable issues.",
            "Closed the week by summarizing what was stabilized, what was documented, and what remains intentionally deferred.",
        ],
    ]
    return task_sets[slot]


def compose_sentence(templates: list[str], blueprint: WeekBlueprint, day_index: int) -> str:
    template = templates[day_index % len(templates)]
    return template.format(
        module_a=blueprint.modules[0],
        module_b=blueprint.modules[1],
        module_c=blueprint.modules[2],
    )


def build_technologies(common_stack: list[str], weekly_stack: list[str], day_index: int) -> list[str]:
    rotation = day_index % len(weekly_stack)
    rotated_weekly = weekly_stack[rotation:] + weekly_stack[:rotation]
    combined = rotated_weekly + common_stack
    unique: list[str] = []

    for item in combined:
        if item not in unique:
            unique.append(item)
        if len(unique) == 6:
            break

    return unique


def select_time_spent(current: date, day_index: int) -> float:
    if current.weekday() >= 5:
        weekend_hours = [5.0, 5.5, 6.0, 4.5]
        return weekend_hours[day_index % len(weekend_hours)]

    weekday_hours = [8.0, 8.5, 9.0, 7.5, 8.0]
    return weekday_hours[day_index % len(weekday_hours)]


def build_weekly_summaries(config: ProjectConfig, entries: list[DailyEntry]) -> list[WeeklySummary]:
    summaries: list[WeeklySummary] = []
    total_weeks = entries[-1].week_number if entries else 0

    for week_number in range(1, total_weeks + 1):
        week_entries = [entry for entry in entries if entry.week_number == week_number]
        blueprint = WEEK_BLUEPRINTS[week_number - 1]
        phase_name = week_entries[0].phase
        technologies = unique_in_order(tech for entry in week_entries for tech in entry.technologies)[:8]
        bugs_fixed = [
            f"Resolved an issue discovered during the week's work: {lowercase_first(week_entries[0].issue).rstrip('.')}.",
            f"Applied a follow-up fix path that aligned with the week's resolution strategy for {blueprint.modules[1]}.",
        ]
        challenges = [
            blueprint.challenge,
            f"Kept the implementation aligned with the weekly focus on {blueprint.focus.lower()} while avoiding cross-module regressions.",
        ]
        learnings = [
            blueprint.learning,
            week_entries[-1].learning,
        ]
        overview = (
            f"Week {week_number:02d} focused on {blueprint.focus.lower()}. "
            f"The work moved steadily across {', '.join(blueprint.modules[:-1])}, and the team closed the week with follow-up work on "
            f"{blueprint.modules[-1]}. One of the biggest outcomes was that the team {lowercase_first(blueprint.achievements[0]).rstrip('.')}."
        )

        summaries.append(
            WeeklySummary(
                week_number=week_number,
                start_date=week_entries[0].entry_date,
                end_date=week_entries[-1].entry_date,
                phase=phase_name,
                focus=blueprint.focus,
                overview=overview,
                features_completed=blueprint.achievements,
                bugs_fixed=bugs_fixed,
                technical_challenges=challenges,
                learnings=learnings,
                technologies=technologies,
                achievements=[
                    f"Completed {blueprint.modules[0]} work with production-oriented validation.",
                    f"Improved reliability around {blueprint.modules[1]} using the week's chosen solution approach.",
                    f"Prepared the next delivery step for {blueprint.modules[2]} without creating extra rework.",
                ],
                daily_entries=week_entries,
            )
        )

    return summaries


def unique_in_order(items) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []

    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result


def lowercase_first(text: str) -> str:
    if not text:
        return text
    return text[0].lower() + text[1:]
