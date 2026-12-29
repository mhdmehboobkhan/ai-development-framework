---
name: adf-ui-ux-review
description: Review UI consistency, responsiveness and accessibility.
disable-model-invocation: true
---
# adf-ui-ux-review

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Inspect design tokens, component index, nearest screen and all consumers of shared styles. Follow approved design; show one representative screen before cross-cutting rollout. Check relevant breakpoints including reported width, keyboard, focus, labels, contrast, loading/empty/error/disabled states, localization and state after mutations. Verify actual rendered UI where permitted.

## Output
Return prioritized findings, viewport evidence and deviations requiring approval.

## QA depth
Inventory routes and shared consumers. Use authorized browser screenshots and real interactions at representative widths/themes; check navigation, clickable affordances, focus, validation, async saves, dialogs, long content, zoom and recovery. Reduce redundant copy without removing necessary disclosures or changing approved design. Distinguish rendered inspection from transactions.

## Interaction quality
Read [interaction feedback](references/interaction-feedback.md) for async transitions, persistent feedback, focus recovery, form errors and visual quality. Inspect the entire action timeline, not only before/after screenshots. Use actual slow or controlled responses when authorized. Review shared consumers before proposing a reusable fix; retain approved design and necessary disclosures.

## Cross-context interactions
Verify notification deep links from other authorized contexts, context switch completion before dependent requests, and safe behavior when access is revoked. Check immediate refusal feedback, preserved drafts, focus and history after asynchronous state changes. Test overlapping polling and navigation; UI sequencing is not a substitute for server-side authorization or concurrency integrity.
