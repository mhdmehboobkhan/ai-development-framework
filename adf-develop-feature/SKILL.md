---
name: adf-develop-feature
description: Implement explicitly requested features using existing conventions.
disable-model-invocation: true
---
# adf-develop-feature

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Classify risk; confirm scope and high-risk plan. Search by behavior for reusable services and UI primitives. Preserve contracts and unrelated changes. Enforce validation and authorization at trusted boundaries; handle errors and async states. Update affected tests and contracts. Run permitted targeted checks; inspect diff. Do not commit or deploy without authorization.

## Output
Return changed files, reused patterns, evidence and unverified items.

## QA depth
Derive applicable cases from ../adf-qa-testing/references/scenario-catalog.md. Enforce tenant, role, resource, entitlement and lifecycle rules on summaries, exports, jobs and notifications. Protect stale edits, concurrent changes and retries with appropriate revisions, transactions and idempotency. Preserve newer edits during async saves. Verify allowed and denied paths, persistence and affected consumers.
