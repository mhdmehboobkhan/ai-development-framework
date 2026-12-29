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

## QA depth
Measure representative populated and empty states, scoped dashboards, filters and pagination. Record artifact, dataset size, cache warmth, query counts and latency; compare like-for-like with bounded workloads.

## Measurement integrity
Use exclusive stable artifacts and deterministic fixtures. Separate cold-cache, warm-cache and environment overhead; report sample count, median/range and outliers. Do not select the best run to hide a regression: explain cache refills and measure repeatable cold and warm query budgets separately. For N+1 compare increasing cardinalities and query fingerprints, not only absolute thresholds. Record unmeasured paths and avoid production extrapolation from local development.

## Bounded lists
For potentially large lists verify server-side pagination, stable ordering, filters and scope before pagination, totals where required, and bounded query counts at increasing cardinalities. Batching alone does not bound payload size. Test page boundaries, empty pages, concurrent changes and representative UI consumers. Measure lock contention and unrelated-request latency when introducing synchronization.
