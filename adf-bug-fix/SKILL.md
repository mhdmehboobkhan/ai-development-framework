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
