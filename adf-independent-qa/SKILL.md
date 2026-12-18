---
name: adf-independent-qa
description: Perform fresh-context independent verification of high-risk work.
disable-model-invocation: true
---
# adf-independent-qa

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Use a separate reviewer/session when available; provide requirements, code and acceptance criteria without implementer conclusions. Stay read-only with respect to product source; use authorized isolated test fixtures. Probe permission boundaries, replay, concurrency, partial failure, lifecycle and privacy. Record reproducible defects; send remediation to implementer; independently retest. If no independent reviewer exists, label self-review honestly.

## Output
Return acceptance verdict, defect tracker and blocked/unverified scenarios.
