---
name: adf-parallel-development
description: Coordinate multiple development agents safely.
disable-model-invocation: true
---
# adf-parallel-development

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Prefer two or three agents only when work is separable. Assign disjoint file ownership and a coordinator; freeze machine-readable contracts. Use isolated worktrees, stack names, ports and databases with permission. Serialize shared test resources; freeze source for gates. Never kill another agent's processes. Inspect unfinished work before integration; verify combined diff and tests.

## Output
Return ownership map, dependencies, integration sequence and verification evidence.

## QA depth
Coordinate shared infrastructure, isolated DB/cache/storage/queues/mail, browser identities, migration numbering and rebuilds. Freeze stable integration checkpoints; never change another session's artifact. One coverage coordinator merges evidence without double counting. Clean only owned resources.

## Isolation contract
Before parallel execution assign each run an immutable source/build snapshot, exclusive test DB lease, distinct browser profile/context or cookie origin, cache/storage/queue/mail namespace and owner. Different ports on one hostname do not isolate cookies. Verify session and artifact markers; never bind-mount a concurrently edited tree for stable evidence. Serialize suites sharing a database, including targeted tests during full regression. If overlap or artifact drift occurs, quarantine affected evidence, stop only owned runs and rerun affected cases. Read ../adf-qa-testing/references/execution.md.

## Coordinator freeze
The coordinator is subject to the same immutable-artifact rule as other agents. During full regression prohibit source edits to the tested snapshot, including generated contracts and shared bind mounts; use separate worktrees for fixes. If source changes mid-run, invalidate affected results and record why. Confirm exclusive leases before each suite.
