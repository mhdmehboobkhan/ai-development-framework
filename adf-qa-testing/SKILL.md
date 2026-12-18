---
name: adf-qa-testing
description: Verify functionality and regressions with isolated test resources.
disable-model-invocation: true
---
# adf-qa-testing

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Confirm environment, artifact version and test DB interlocks before execution. Use disposable fixtures, deterministic clocks and isolated ports; respect project build policy. Test acceptance criteria, negative cases, retries and affected paths. Browser-check relevant journeys and viewports when available. Run targeted suites first, frozen-source gates when required. Clean up only owned resources.

## Output
Return exact commands, pass/fail/skip counts, manual evidence and not-run reasons.
