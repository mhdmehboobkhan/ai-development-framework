---
name: adf-bug-fix
description: Diagnose and fix defects at their root cause.
disable-model-invocation: true
---
# adf-bug-fix

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Reproduce at reported input, role, viewport and environment. Check data, config, cache and artifact identity before code. Trace cause; distinguish hypothesis from evidence. Add a regression test where feasible; apply smallest fix and test sibling paths. After two failed approaches stop and reassess. Never suppress errors or weaken controls to pass tests.

## Output
Return cause, fix, regression evidence and limitations.

## QA depth
Reproduce through actual UI where available; inspect persistence and side effects. Test sibling consumers, denied cases, retry and concurrency where relevant. Add regression that fails before fix when feasible.

## Regression surface
Trace every caller and alternative entry point, including privileged/system actors, background jobs, old records, feature-off states and alternate UI consumers. For shared authorization changes test both allowed and denied paths; a fail-closed regression is still a defect. Verify the regression fails on the old artifact when safe, then passes on the fix. Reproduce the original browser defect after the fix, including interim feedback and persistence; a unit test alone does not close browser evidence.

## Shared-state root causes
For races map all readers/writers and the persistence boundary, including apparently read-only requests, middleware, polls and other tabs. A client-side sequencing fix does not prove server-side safety. Check adjacent cache consumers, query validation, and public/private projections after invalidation changes. Prefer atomic domain transitions and bounded fixes; require architecture approval for broad locking or storage changes. Retest actual overlap and unchanged consumers.
