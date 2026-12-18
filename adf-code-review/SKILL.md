---
name: adf-code-review
description: Review a diff for correctness and regressions.
disable-model-invocation: true
---
# adf-code-review

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Inspect actual diff and relevant callers, requirements and tests. Prioritize defects: scope, authorization, state, data loss, concurrency, error handling, duplication, contracts and compatibility. Check test assertions and evidence rather than trusting summaries. Do not edit by default.

## Output
Return severity-ranked findings with file/line, impact, evidence and suggested fix; state coverage limits.
