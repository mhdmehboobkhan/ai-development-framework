---
name: adf-live-data-change
description: Plan and safely execute authorized bulk or production data changes.
disable-model-invocation: true
---
# adf-live-data-change

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Confirm environment and exact scope; map storage formats, references, rules and history. Estimate read load and serialize heavy jobs. Validate targets and sample scan accuracy. Obtain authorization for backup and verify recoverability; dry run with expected counts; get explicit apply approval. Use bounded batches and transactional or reversible writes. Stop on mismatch; rollback only as authorized. Verify read-back and rendered output accounting for caches.

## Output
Return counts, backup/rollback references, verification and unresolved items; no production action implied by invocation.
