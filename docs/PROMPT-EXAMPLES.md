# Copyable prompt examples

Choose one level per task. Replace illustrative details with your actual project context. Basic prompts may require clarification; advanced prompts specify boundaries. Never paste secrets.

## adf-product-context

### Basic
```text
/adf-product-context
Understand this project.
```

### Recommended
```text
/adf-product-context
Map the checkout module before we change it.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-product-context
Map the checkout module before we change it.
Read project instructions, map the relevant module and identify existing patterns and contradictory requirements. Do not edit.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-product-strategy

### Basic
```text
/adf-product-strategy
Evaluate this idea.
```

### Recommended
```text
/adf-product-strategy
Compare subscription and usage-based models.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-product-strategy
Compare subscription and usage-based models.
Compare options, target users, assumptions, validation experiments and trade-offs. Do not implement.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-feature-plan

### Basic
```text
/adf-feature-plan
Plan this feature.
```

### Recommended
```text
/adf-feature-plan
Plan a refund workflow without implementing it.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-feature-plan
Plan a refund workflow without implementing it.
Include acceptance criteria, affected consumers, permissions, data changes, rollback and tests. Wait for approval before implementation.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-parallel-development

### Basic
```text
/adf-parallel-development
Plan parallel work.
```

### Recommended
```text
/adf-parallel-development
Split API and UI work without overlapping files.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-parallel-development
Split API and UI work without overlapping files.
Assign disjoint file ownership, freeze contracts, isolate test resources and define integration order. Do not merge or kill other agents' processes.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-develop-feature

### Basic
```text
/adf-develop-feature
Implement the approved feature.
```

### Recommended
```text
/adf-develop-feature
Implement the approved booking feature.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-develop-feature
Implement the approved booking feature.
Implement only approved scope, reuse existing patterns, add targeted tests and report evidence. Do not commit or deploy.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-bug-fix

### Basic
```text
/adf-bug-fix
Fix the login issue.
```

### Recommended
```text
/adf-bug-fix
Fix duplicate submissions on retry.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-bug-fix
Fix duplicate submissions on retry.
Reproduce, trace the root cause, add regression coverage and check sibling paths. Never weaken security to pass tests.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-refactor

### Basic
```text
/adf-refactor
Refactor this module.
```

### Recommended
```text
/adf-refactor
Extract duplicated validation without changing behavior.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-refactor
Extract duplicated validation without changing behavior.
Capture behavior first, preserve contracts and permissions, make small changes and compare results.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-contract-sync

### Basic
```text
/adf-contract-sync
Check API and frontend alignment.
```

### Recommended
```text
/adf-contract-sync
Synchronize API response types with the frontend.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-contract-sync
Synchronize API response types with the frontend.
Identify authoritative schema, consumers, errors, nullability and compatibility. Ask before breaking changes.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-parity-check

### Basic
```text
/adf-parity-check
Compare admin and portal behavior.
```

### Recommended
```text
/adf-parity-check
Compare admin and portal billing rules.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-parity-check
Compare admin and portal billing rules.
Compare all relevant entry points against the authoritative rule. Distinguish intentional differences; report before editing.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-convention-guard

### Basic
```text
/adf-convention-guard
Prevent this mistake recurring.
```

### Recommended
```text
/adf-convention-guard
Prevent hardcoded translation strings from recurring.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-convention-guard
Prevent hardcoded translation strings from recurring.
Identify the recurring correction, its scope and existing rules; propose a guard and obtain approval before changing it.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-code-review

### Basic
```text
/adf-code-review
Review my changes.
```

### Recommended
```text
/adf-code-review
Review this diff for regressions and authorization gaps.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-code-review
Review this diff for regressions and authorization gaps.
Review the actual diff and callers for correctness, security, data loss and missing tests. Report severity, evidence and fixes; do not edit.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-qa-testing

### Basic
```text
/adf-qa-testing
Test this feature.
```

### Recommended
```text
/adf-qa-testing
Test the checkout flow in an isolated environment.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-qa-testing
Test the checkout flow in an isolated environment.
Confirm isolated test resources, test negative cases and report exact commands/counts and skipped checks.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-independent-qa

### Basic
```text
/adf-independent-qa
Independently review this implementation.
```

### Recommended
```text
/adf-independent-qa
Independently verify the refund implementation.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-independent-qa
Independently verify the refund implementation.
Use a fresh reviewer with requirements and code but not implementer conclusions. Record reproducible defects and independent retest status.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-ui-ux-review

### Basic
```text
/adf-ui-ux-review
Review this interface.
```

### Recommended
```text
/adf-ui-ux-review
Review the dashboard at phone and desktop widths.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-ui-ux-review
Review the dashboard at phone and desktop widths.
Check design tokens, shared consumers, responsive widths, keyboard, focus, long text and error states. Report actual browser evidence.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-security-audit

### Basic
```text
/adf-security-audit
Audit security.
```

### Recommended
```text
/adf-security-audit
business-logic Review the payment lifecycle.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-security-audit
business-logic Review the payment lifecycle.
Review authorization, state transitions, idempotency, concurrency and reconciliation. Use synthetic fixtures; report findings before fixes.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-database-review

### Basic
```text
/adf-database-review
Review this migration.
```

### Recommended
```text
/adf-database-review
Review the new booking migration.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-database-review
Review the new booking migration.
Check actual engine, constraints, locks, indexes, migration compatibility and rollback. No shared DB writes.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-live-data-change

### Basic
```text
/adf-live-data-change
Plan this bulk change.
```

### Recommended
```text
/adf-live-data-change
Plan a scoped URL replacement; do not apply yet.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-live-data-change
Plan a scoped URL replacement; do not apply yet.
Map storage and references, propose authorized backup, dry-run counts and rollback. Stop before applying.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-performance-review

### Basic
```text
/adf-performance-review
Investigate this slowdown.
```

### Recommended
```text
/adf-performance-review
Investigate slow product listing queries.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-performance-review
Investigate slow product listing queries.
Collect a bounded baseline, inspect relevant query/render paths and propose measured changes. No heavy production scans.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-release-check

### Basic
```text
/adf-release-check
Check release readiness.
```

### Recommended
```text
/adf-release-check
Check the staging build for production readiness.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-release-check
Check the staging build for production readiness.
Identify exact revision, target, tests, configuration, migrations, rollback and smoke checks. Report go/no-go; do not deploy.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-deploy-iis-ftp

### Basic
```text
/adf-deploy-iis-ftp
Prepare a staging deployment.
```

### Recommended
```text
/adf-deploy-iis-ftp
Prepare an incremental staging deployment; wait for upload approval.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-deploy-iis-ftp
Prepare an incremental staging deployment; wait for upload approval.
Confirm target, exact deployed baseline, committed revision, encrypted saved session, rollback and migration implications. Generate scripts only; wait for explicit upload approval.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-handover

### Basic
```text
/adf-handover
Prepare a handover.
```

### Recommended
```text
/adf-handover
Summarize current progress for the next agent.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-handover
Summarize current progress for the next agent.
Reconcile actual working state, changed files, verified/unverified items and next steps. Keep it one page.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-laravel-development

### Basic
```text
/adf-laravel-development
Review this Laravel service.
```

### Recommended
```text
/adf-laravel-development
Review this Laravel queue job.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-laravel-development
Review this Laravel queue job.
Inspect installed versions, reuse policies/services, check transaction and queue boundaries, and use isolated tests.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-nextjs-development

### Basic
```text
/adf-nextjs-development
Review this Next.js page.
```

### Recommended
```text
/adf-nextjs-development
Fix stale data after a mutation.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-nextjs-development
Fix stale data after a mutation.
Inspect version, server/client boundaries, cache invalidation, typed contracts and responsive behavior. Run permitted checks.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-nopcommerce-development

### Basic
```text
/adf-nopcommerce-development
Review this plugin.
```

### Recommended
```text
/adf-nopcommerce-development
Review this plugin upgrade.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-nopcommerce-development
Review this plugin upgrade.
Inspect exact fork/version, plugin output, migration conventions, permissions and locale resources. Respect build policy.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-wordpress-development

### Basic
```text
/adf-wordpress-development
Investigate this WordPress issue.
```

### Recommended
```text
/adf-wordpress-development
Investigate a WPForms plugin conflict.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-wordpress-development
Investigate a WPForms plugin conflict.
Inspect existing theme/plugins and site environment. Preserve functionality, use supported APIs and verify rendered output; no live changes.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-webflow-development

### Basic
```text
/adf-webflow-development
Review this Webflow component.
```

### Recommended
```text
/adf-webflow-development
Review a shared component before changing it.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-webflow-development
Review a shared component before changing it.
Confirm site and staging target, inspect shared classes and breakpoints, preserve SEO and CRM contracts; no publish.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-wordpress-ui-design

### Basic
```text
/adf-wordpress-ui-design
Improve this website design.
```

### Recommended
```text
/adf-wordpress-ui-design
Create a premium visual direction from this brief.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-wordpress-ui-design
Create a premium visual direction from this brief.
Derive brand-specific tokens, composition and responsive states. Preserve backend and show a reference page before broad changes unless authorized.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-wordpress-architecture

### Basic
```text
/adf-wordpress-architecture
Plan the editable backend.
```

### Recommended
```text
/adf-wordpress-architecture
Plan ACF fields for this portfolio site.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-wordpress-architecture
Plan ACF fields for this portfolio site.
Inventory CPTs, relationships, fields, sections and settings. Verify ACF/SCF version and propose architecture before implementation.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## adf-wordpress-mvp-build

### Basic
```text
/adf-wordpress-mvp-build
direct
Build a website from the attached brief.
```

### Recommended
```text
/adf-wordpress-mvp-build
direct Build a site from this business brief.
Follow project conventions and report what was actually verified.
```

### Advanced
```text
/adf-wordpress-mvp-build
direct Build a site from this business brief.
Inspect brief, assets and existing site; coordinate specialist instructions, all routes and states, editable content and visual QA. Show homepage for approval unless full autonomous build is authorized. No deployment.
Report blockers and unverified items. Do not commit, push or deploy unless explicitly authorized.
```

## Risk-based QA and browser execution
Use `/adf-qa-testing full` for broad acceptance, `browser` for actual UI transactions, `permissions`, `concurrency`, `configuration`, `regression`, `quick`, or `continue` to resume. Default selects risk-appropriate coverage. Explicitly authorize test-and-fix if desired; otherwise report defects. The skill derives applicable scenarios, maintains a persistent coverage matrix, uses available authorized browser tooling and separates rendered pages, transactions, API tests and external verification. Browser tooling must be configured separately. See [QA skill](../adf-qa-testing/SKILL.md).
