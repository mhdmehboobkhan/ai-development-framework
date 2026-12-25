---
name: adf-parity-check
description: Find inconsistent implementations across related surfaces.
disable-model-invocation: true
---
# adf-parity-check

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Identify authoritative business rule and enumerate admin, portal, mobile, API, reports, jobs and exports where applicable. Compare semantics, permissions, rounding, dates and state labels. Trace differences to source; do not assume intentional differences are bugs. Propose consolidation and test representative paths.

## Output
Return consumer matrix, confirmed mismatches and proposed fixes; read-only by default.

## QA depth
Compare actual authorized interactions and persisted outcomes across equivalent consumers, including role/plan gates, recovery and lifecycle. Shared components alone do not establish parity.
