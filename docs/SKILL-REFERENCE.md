# Skill reference

The linked SKILL.md is authoritative. Project instructions and explicit scope apply; no skill grants permissions.

## [adf-product-context](../adf-product-context/SKILL.md)

**Use when:** Joining an unfamiliar project or module.

**Expected output:** Map stack, constraints, existing patterns and unresolved decisions; read-only.

**Scope and checks:** Read project instructions, map the relevant module and identify existing patterns and contradictory requirements. Do not edit.

**Example:**
```text
/adf-product-context
Map the checkout module before we change it.
```

## [adf-product-strategy](../adf-product-strategy/SKILL.md)

**Use when:** Evaluating ideas or roadmap priorities.

**Expected output:** Compare options, assumptions, validation and trade-offs; no coding.

**Scope and checks:** Compare options, target users, assumptions, validation experiments and trade-offs. Do not implement.

**Example:**
```text
/adf-product-strategy
Compare subscription and usage-based models.
```

## [adf-feature-plan](../adf-feature-plan/SKILL.md)

**Use when:** Planning a medium or high-risk feature.

**Expected output:** Acceptance criteria, affected files, contracts, risks and test plan.

**Scope and checks:** Include acceptance criteria, affected consumers, permissions, data changes, rollback and tests. Wait for approval before implementation.

**Example:**
```text
/adf-feature-plan
Plan a refund workflow without implementing it.
```

## [adf-parallel-development](../adf-parallel-development/SKILL.md)

**Use when:** Coordinating multiple agents.

**Expected output:** Ownership, contract freeze, isolated work and integration sequence.

**Scope and checks:** Assign disjoint file ownership, freeze contracts, isolate test resources and define integration order. Do not merge or kill other agents' processes.

**Example:**
```text
/adf-parallel-development
Split API and UI work without overlapping files.
```

## [adf-develop-feature](../adf-develop-feature/SKILL.md)

**Use when:** Implementing an explicitly requested feature.

**Expected output:** Scoped implementation, reuse and verification evidence.

**Scope and checks:** Implement only approved scope, reuse existing patterns, add targeted tests and report evidence. Do not commit or deploy.

**Example:**
```text
/adf-develop-feature
Implement the approved booking feature.
```

## [adf-bug-fix](../adf-bug-fix/SKILL.md)

**Use when:** Investigating a reproducible defect.

**Expected output:** Root cause, minimal fix and regression evidence.

**Scope and checks:** Reproduce, trace the root cause, add regression coverage and check sibling paths. Never weaken security to pass tests.

**Example:**
```text
/adf-bug-fix
Fix duplicate submissions on retry.
```

## [adf-refactor](../adf-refactor/SKILL.md)

**Use when:** Improving structure without behavior changes.

**Expected output:** Scoped structural changes and equivalence checks.

**Scope and checks:** Capture behavior first, preserve contracts and permissions, make small changes and compare results.

**Example:**
```text
/adf-refactor
Extract duplicated validation without changing behavior.
```

## [adf-contract-sync](../adf-contract-sync/SKILL.md)

**Use when:** Keeping API and consumers aligned.

**Expected output:** Schema/consumer diff and compatibility checks.

**Scope and checks:** Identify authoritative schema, consumers, errors, nullability and compatibility. Ask before breaking changes.

**Example:**
```text
/adf-contract-sync
Synchronize API response types with the frontend.
```

## [adf-parity-check](../adf-parity-check/SKILL.md)

**Use when:** Checking equivalent rules across surfaces.

**Expected output:** Consumer matrix and confirmed inconsistencies.

**Scope and checks:** Compare all relevant entry points against the authoritative rule. Distinguish intentional differences; report before editing.

**Example:**
```text
/adf-parity-check
Compare admin and portal billing rules.
```

## [adf-convention-guard](../adf-convention-guard/SKILL.md)

**Use when:** Preventing recurring mistakes.

**Expected output:** Scoped rule and proposed or approved automated guard.

**Scope and checks:** Identify the recurring correction, its scope and existing rules; propose a guard and obtain approval before changing it.

**Example:**
```text
/adf-convention-guard
Prevent hardcoded translation strings from recurring.
```

## [adf-code-review](../adf-code-review/SKILL.md)

**Use when:** Reviewing changes before integration.

**Expected output:** Severity-ranked findings with evidence; read-only by default.

**Scope and checks:** Review the actual diff and callers for correctness, security, data loss and missing tests. Report severity, evidence and fixes; do not edit.

**Example:**
```text
/adf-code-review
Review this diff for regressions and authorization gaps.
```

## [adf-qa-testing](../adf-qa-testing/SKILL.md)

**Use when:** Verifying acceptance and regressions.

**Expected output:** Actual commands, results and unverified cases.

**Scope and checks:** Confirm isolated test resources, test negative cases and report exact commands/counts and skipped checks.

**Example:**
```text
/adf-qa-testing
Test the checkout flow in an isolated environment.
```

## [adf-independent-qa](../adf-independent-qa/SKILL.md)

**Use when:** Obtaining fresh-context verification.

**Expected output:** Independent findings and retest status; self-review labeled if necessary.

**Scope and checks:** Use a fresh reviewer with requirements and code but not implementer conclusions. Record reproducible defects and independent retest status.

**Example:**
```text
/adf-independent-qa
Independently verify the refund implementation.
```

## [adf-ui-ux-review](../adf-ui-ux-review/SKILL.md)

**Use when:** Reviewing existing interfaces across stacks.

**Expected output:** Responsive, accessibility and consistency findings.

**Scope and checks:** Check design tokens, shared consumers, responsive widths, keyboard, focus, long text and error states. Report actual browser evidence.

**Example:**
```text
/adf-ui-ux-review
Review the dashboard at phone and desktop widths.
```

## [adf-security-audit](../adf-security-audit/SKILL.md)

**Use when:** Reviewing security comprehensively or by lens.

**Expected output:** Risk-ranked evidence and remediation recommendations.

**Scope and checks:** Review authorization, state transitions, idempotency, concurrency and reconciliation. Use synthetic fixtures; report findings before fixes.

**Example:**
```text
/adf-security-audit
business-logic Review the payment lifecycle.
```

## [adf-database-review](../adf-database-review/SKILL.md)

**Use when:** Reviewing schema and data integrity.

**Expected output:** Migration, constraints, concurrency and rollback risks.

**Scope and checks:** Check actual engine, constraints, locks, indexes, migration compatibility and rollback. No shared DB writes.

**Example:**
```text
/adf-database-review
Review the new booking migration.
```

## [adf-live-data-change](../adf-live-data-change/SKILL.md)

**Use when:** Planning authorized bulk or production changes.

**Expected output:** Dry-run counts, backup/rollback plan and read-back evidence.

**Scope and checks:** Map storage and references, propose authorized backup, dry-run counts and rollback. Stop before applying.

**Example:**
```text
/adf-live-data-change
Plan a scoped URL replacement; do not apply yet.
```

## [adf-performance-review](../adf-performance-review/SKILL.md)

**Use when:** Investigating measured bottlenecks.

**Expected output:** Baseline, evidence-ranked causes and remeasurement.

**Scope and checks:** Collect a bounded baseline, inspect relevant query/render paths and propose measured changes. No heavy production scans.

**Example:**
```text
/adf-performance-review
Investigate slow product listing queries.
```

## [adf-release-check](../adf-release-check/SKILL.md)

**Use when:** Assessing readiness before deployment.

**Expected output:** Go/no-go, blockers and rollback requirements.

**Scope and checks:** Identify exact revision, target, tests, configuration, migrations, rollback and smoke checks. Report go/no-go; do not deploy.

**Example:**
```text
/adf-release-check
Check the staging build for production readiness.
```

## [adf-deploy-iis-ftp](../adf-deploy-iis-ftp/SKILL.md)

**Use when:** Deploying approved committed IIS artifacts.

**Expected output:** WinSCP scripts, verified transfer and deployment report.

**Scope and checks:** Confirm target, exact deployed baseline, committed revision, encrypted saved session, rollback and migration implications. Generate scripts only; wait for explicit upload approval.

**Example:**
```text
/adf-deploy-iis-ftp
Prepare an incremental staging deployment; wait for upload approval.
```

## [adf-handover](../adf-handover/SKILL.md)

**Use when:** Ending or resuming a work session.

**Expected output:** Compact current state, evidence, blockers and next steps.

**Scope and checks:** Reconcile actual working state, changed files, verified/unverified items and next steps. Keep it one page.

**Example:**
```text
/adf-handover
Summarize current progress for the next agent.
```

## [adf-laravel-development](../adf-laravel-development/SKILL.md)

**Use when:** Laravel/PHP implementation or review.

**Expected output:** Version-aware service, policy, transaction and test guidance.

**Scope and checks:** Inspect installed versions, reuse policies/services, check transaction and queue boundaries, and use isolated tests.

**Example:**
```text
/adf-laravel-development
Review this Laravel queue job.
```

## [adf-nextjs-development](../adf-nextjs-development/SKILL.md)

**Use when:** Next.js/React/TypeScript implementation or review.

**Expected output:** Routing, server/client boundaries, caching and UI checks.

**Scope and checks:** Inspect version, server/client boundaries, cache invalidation, typed contracts and responsive behavior. Run permitted checks.

**Example:**
```text
/adf-nextjs-development
Fix stale data after a mutation.
```

## [adf-nopcommerce-development](../adf-nopcommerce-development/SKILL.md)

**Use when:** nopCommerce/ASP.NET maintenance.

**Expected output:** Plugin, migration, locale and artifact checks.

**Scope and checks:** Inspect exact fork/version, plugin output, migration conventions, permissions and locale resources. Respect build policy.

**Example:**
```text
/adf-nopcommerce-development
Review this plugin upgrade.
```

## [adf-wordpress-development](../adf-wordpress-development/SKILL.md)

**Use when:** Maintaining existing WordPress sites.

**Expected output:** Hooks, plugins, Elementor, content safety and cache-aware verification.

**Scope and checks:** Inspect existing theme/plugins and site environment. Preserve functionality, use supported APIs and verify rendered output; no live changes.

**Example:**
```text
/adf-wordpress-development
Investigate a WPForms plugin conflict.
```

## [adf-webflow-development](../adf-webflow-development/SKILL.md)

**Use when:** Maintaining Webflow and integrations.

**Expected output:** Shared class/breakpoint, staging and CRM checks.

**Scope and checks:** Confirm site and staging target, inspect shared classes and breakpoints, preserve SEO and CRM contracts; no publish.

**Example:**
```text
/adf-webflow-development
Review a shared component before changing it.
```

## [adf-wordpress-ui-design](../adf-wordpress-ui-design/SKILL.md)

**Use when:** Creating or refining a bespoke visual direction.

**Expected output:** Tokens, composition, responsive design and visual review.

**Scope and checks:** Derive brand-specific tokens, composition and responsive states. Preserve backend and show a reference page before broad changes unless authorized.

**Example:**
```text
/adf-wordpress-ui-design
Create a premium visual direction from this brief.
```

## [adf-wordpress-architecture](../adf-wordpress-architecture/SKILL.md)

**Use when:** Designing editable WordPress structure.

**Expected output:** CPT/field map, templates, settings and migration plan.

**Scope and checks:** Inventory CPTs, relationships, fields, sections and settings. Verify ACF/SCF version and propose architecture before implementation.

**Example:**
```text
/adf-wordpress-architecture
Plan ACF fields for this portfolio site.
```

## [adf-wordpress-mvp-build](../adf-wordpress-mvp-build/SKILL.md)

**Use when:** Coordinating a complete website.

**Expected output:** Master workflow loading specialists, full route/state inventory and handoff.

**Scope and checks:** Inspect brief, assets and existing site; coordinate specialist instructions, all routes and states, editable content and visual QA. Show homepage for approval unless full autonomous build is authorized. No deployment.

**Example:**
```text
/adf-wordpress-mvp-build
direct Build a site from this business brief.
```

## Risk-based QA and browser execution
Use `/adf-qa-testing full` for broad acceptance, `browser` for actual UI transactions, `permissions`, `concurrency`, `configuration`, `regression`, `quick`, or `continue` to resume. Default selects risk-appropriate coverage. Explicitly authorize test-and-fix if desired; otherwise report defects. The skill derives applicable scenarios, maintains a persistent coverage matrix, uses available authorized browser tooling and separates rendered pages, transactions, API tests and external verification. Browser tooling must be configured separately. See [QA skill](../adf-qa-testing/SKILL.md).
