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

## QA depth
Read ../adf-qa-testing/SKILL.md and relevant references explicitly. Derive expected outcomes independently; use real separate browser identities, negative direct requests, reload/read-back, revoke/restore with old drafts and fresh recovery. Keep source read-only; separately authorized remediation is not independent review. Arrange fresh review for high-risk fixes.

## Independence labels
Distinguish implementer self-retest, fresh-context same-agent-family review, separate reviewer/team verification and owner acceptance. Record reviewer scope, artifact and whether prior conclusions were withheld. A fresh-context review of a pre-fix diff does not independently verify later fixes; re-review high-risk changes on the final artifact. Do not claim independent acceptance if unavailable.
