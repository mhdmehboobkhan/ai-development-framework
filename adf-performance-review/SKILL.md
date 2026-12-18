---
name: adf-performance-review
description: Investigate measured performance bottlenecks.
disable-model-invocation: true
---
# adf-performance-review

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Define metric, workload and environment; collect baseline with authorized bounded tools. Inspect query plans, N+1, pagination, cache behavior, network and rendering as applicable. Avoid heavy production scans without approval. Change one justified bottleneck at a time only when asked; remeasure under comparable conditions.

## Output
Return baseline, evidence-ranked causes, proposals and measured or unverified outcomes.
