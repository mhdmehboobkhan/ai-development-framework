---
name: adf-handover
description: Maintain concise current state and session continuity.
disable-model-invocation: true
---
# adf-handover

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Read current status and actual git/work state. Reconcile stale or superseded decisions; update only canonical project-approved documents when authorized. Keep current state separate from history; link evidence rather than duplicate it. Record changed files, verified/unverified work, blockers and next steps. Do not commit automatically.

## Output
Return a compact handover, ideally one page, without secrets or unrelated project details.

## QA depth
Maintain concise current checkpoint and linked coverage matrix/history. Record artifact and dirty state, environment, roles/fixtures, evidence levels, partial/blocked/not-run cases, residual data and next action. Reconcile superseded entries. Keep task-specific plans/specifications/reports together in approved task directory; archive accepted packages together.

## Canonical checkpoint
Maintain one current snapshot with timestamp, local/remote/deployed revisions, dirty state, migration and test counts, coverage totals, blockers and next action. Move superseded snapshots to dated history or label them historical. Reconcile conflicting current summaries and validate links after archive moves. Verify actual remote refs when accessible; distinguish reported from observed deployment. Do not leave old counts or branch states presented as current. Preserve historical evidence unchanged.

## Repository and runtime reconciliation
Respect the project's explicit repository ownership and mirroring policy. Verify roots, remote refs, dirty state and unpushed commits; do not infer deployment from a push or generic health response. Label historical revisions and counts, distinguish docs-only from code changes, and record the exact artifact for each test suite. Record skill activation versus manual fallback honestly.
