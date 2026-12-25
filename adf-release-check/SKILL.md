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
