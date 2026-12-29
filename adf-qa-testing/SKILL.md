---
name: adf-qa-testing
description: Derive and execute risk-based functional, browser and regression QA with resumable evidence.
disable-model-invocation: true
argument-hint: "[quick|functional|browser|permissions|concurrency|configuration|regression|full|continue] [scope]"
---
# QA testing
## Boundaries
Follow explicit scope and trusted project rules. Preserve existing work and protected modules. Default to testing and reporting; fix confirmed defects only with explicit authorization. Stop for unresolved business rules, architecture or security policy changes. Never commit, push, deploy, reset shared data, access non-local systems, send real messages or charge money without applicable authorization. Never disclose secrets or client material. Report only checks actually performed.
## Modes
Choose risk-appropriate coverage if omitted: quick for narrow low-risk changes, functional for substantial workflows, full for broad acceptance. Browser prioritizes actual UI transactions; permissions, concurrency, configuration and regression focus those dimensions; continue resumes the current matrix. Test-and-fix requires separate explicit authorization.
## Workflow
1. Read current handoff, requirements, source/diff, revision and dirty state. Confirm running artifact, environment, test DB interlocks, browser capabilities and exclusions. Read [execution](references/execution.md).
2. Inventory routes, actions, actors, states, permissions, settings, contracts, jobs and dependencies. Automatically derive applicable scenarios using [scenario catalog](references/scenario-catalog.md). Maintain [coverage matrix](templates/coverage-matrix.md); prioritize risk, record exclusions.
3. Run cheap safety preflight and targeted tests as appropriate. For functional/browser/full, use authorized in-app browser for real interactions and connected transactions; use supported browser automation if unavailable. Read [browser workflow](references/browser-workflow.md). Never substitute page rendering or API tests for browser transactions.
4. Verify persisted state after reload or separate session, denied outcomes and side effects. Exercise multiple identities, lifecycle, stale tabs, retries, configuration and integration failure where applicable. Use isolated fixtures and local adapters.
5. Reproduce defects; if authorized, fix root cause minimally, add regression tests and retest affected paths. Continue independent cases when blocked.
6. Checkpoint after meaningful batches and before context limits. Resume from evidence; invalidate affected evidence after changes. Broad regression at stable checkpoints. Clean only owned resources; record residual changes.
7. Report using [evidence](references/evidence.md) and [report template](templates/verification-report.md). Separate implementation, local QA, independent review, external verification and owner acceptance.
Read only relevant references; full covers applicable categories, not every permutation. If tools/references unavailable, report and use authorized equivalents; never invent evidence.

## Completion gate
Track every applicable scenario to its required evidence, not merely a completed phase. A browser-discovered defect requires browser re-verification on the fixed artifact before PASS, unless an explicitly approved alternative evidence rule applies. Maintain a fix-to-retest queue and finish local gaps or report them explicitly. Read [execution](references/execution.md) for exclusive resource leases and [evidence](references/evidence.md) for closure.

## Concurrent requests and final artifact
For shared-state risks read [concurrent requests](references/concurrent-requests.md). Exercise actual overlapping requests with controlled ordering, not just sequential stale tabs. Record simulated interleavings separately from actual parallel evidence. Run full gates on a frozen final artifact; reuse an unchanged component's prior suite only with documented dependency/diff proof and explicit evidence scope.
