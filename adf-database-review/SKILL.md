---
name: adf-database-review
description: Review schema, migrations and data integrity.
disable-model-invocation: true
---
# adf-database-review

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Inspect actual database engine, migration conventions and consumers. Check compatibility, constraints, indexes, locks, transaction boundaries, precision, retention and restore consistency. Never edit deployed migration history by default; use forward migrations unless an explicitly approved project convention applies. Do not run shared DB writes, dumps or resets without approval.

## Output
Return risk-ranked findings, migration plan and verification/rollback requirements.

## QA depth
Check tenant-scoped uniqueness, duplicate prevention, locks, revisions and concurrent lifecycle transitions. Verify denied/failed operations leave data unchanged and fresh writes recover. Use disposable DB for destructive checks.
