---
name: adf-release-check
description: Assess release readiness without deploying.
disable-model-invocation: true
---
# adf-release-check

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Identify exact source revision/artifact, target environment and approval policy. Check observed CI, required tests, config/secret isolation, migrations, seeds, plugin artifacts, workers, cache, target OS parity and smoke tests. Confirm rollback compatibility and authorized backup plan. Distinguish sandbox, demo and real provider evidence. Never publish, push, migrate or dump by invocation alone.

## Output
Return go/no-go, blockers, manual steps, rollback and post-release checks.

## QA depth
Read coverage matrix and independent verdict for exact artifact. Separate page review, browser transactions, API tests, simulated integrations, real external verification and owner acceptance. Require disposition of applicable security, data, concurrency, accessibility, performance, migration and rollback risks. Blocked/skipped is not passed.

## Completion versus acceptance
Report execution-phase completion, automated regression, required scenario evidence, independent review, external gates and owner acceptance separately. Reconcile the fix-to-retest queue and all partial/not-run rows against exact artifact. Do not declare release-ready because every phase ran or no FAIL rows remain. Document explicit risk acceptance, scope exclusions and unresolved blockers; no deployment authorization is implied.

## Runtime identity and gate provenance
When authorized, compare remote revision, release pointer, running image IDs/digests and build metadata with expected artifact; a healthy endpoint or generic version string alone is insufficient. Record actual observed versus reported identity, backup verification, migration compatibility, rollback and worker/runtime health. For split suite revisions prove unchanged component and dependency scope before reusing evidence; otherwise rerun. Distinguish signed-out smoke from authenticated transactions and development acceptance from commercial launch.
