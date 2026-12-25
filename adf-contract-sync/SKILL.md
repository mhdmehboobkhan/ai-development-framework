---
name: adf-contract-sync
description: Prevent API and client contract drift.
disable-model-invocation: true
---
# adf-contract-sync

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Locate authoritative schema and actual implementation. Enumerate request/response fields, errors, auth, nullability and versioning. Freeze or regenerate machine-readable contract using existing tools; generate client types where supported. Check consumers and compatibility; require approval for breaking changes. Run drift and integration checks.

## Output
Return contract diff, affected consumers and check results.

## QA depth
Verify consumers send revision/idempotency fields where required and handle conflict, denial, validation and retry. Check old-client compatibility without weakening authorization.
