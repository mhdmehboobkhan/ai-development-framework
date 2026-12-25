---
name: adf-feature-plan
description: Plan medium or high-risk features without implementing.
disable-model-invocation: true
---
# adf-feature-plan

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Restate intent and acceptance criteria; identify existing patterns, affected consumers, contracts, data, permissions, UI states, migrations and rollback. For lifecycle changes enumerate transitions, retries and failure paths. Freeze contracts before parallel work. Ask about missing business rules; stop for approval on high-risk changes.

## Output
Return a scoped plan, file ownership, test matrix and approval checkpoints.

## QA depth
Derive acceptance and negative cases using ../adf-qa-testing/references/scenario-catalog.md. Map actors, transitions, permission/entitlement/config changes, concurrency, persistence and side effects. Define expected outcomes before coding.
