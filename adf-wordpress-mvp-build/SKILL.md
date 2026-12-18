---
name: adf-wordpress-mvp-build
description: Coordinate a complete bespoke WordPress website from a brief, existing site, prototype or approved design.
disable-model-invocation: true
argument-hint: "[direct|prototype|redesign|design|continue] [brief]"
---
# WordPress MVP build

## Scope and routing
Read $ARGUMENTS as the user's request. Discussion is not permission to edit. Inspect trusted project instructions, existing work, stack, inputs and environment first. Explicit project requirements take precedence over these defaults. Never deploy, push, reset data, install paid dependencies or access private systems without authorization.

Choose a mode if omitted and state the reason:
- direct: brief/brand assets to a working WordPress reference page; no Figma required.
- prototype: build a local browser HTML/CSS/JS prototype with representative responsive screens and interactions; seek approval before production-theme implementation unless explicitly authorized to proceed.
- redesign: read-only audit of the supplied existing site, content, URLs, brand and functionality; propose creative direction and migration scope; use direct or prototype as appropriate.
- design: inspect all approved artboards, source exports, assets and interactions; translate into WordPress without redesigning approved identity.
- continue: reconcile actual implementation, accepted design and outstanding route/state inventory before resuming.

## Load specialists explicitly
Read sibling ../adf-wordpress-ui-design/SKILL.md and ../adf-wordpress-architecture/SKILL.md from this skill's installed directory, plus their relevant references. If relative resolution fails, locate them in the same global skills root. Apply their instructions directly; do not assume automatic skill invocation. Read ../adf-wordpress-development/SKILL.md for technical changes and ../adf-ui-ux-review/SKILL.md for final review. Load security/QA/release skills only as risk warrants. If unavailable, report the missing dependency and do not invent its contents.

## Execution
1. Inventory inputs, approved design versions, routes, content, assets, integrations and states. Preserve complete design URLs privately; if inaccessible, use supplied exports/screenshots and disclose gaps. Never confuse viewer chrome or PDF page breaks with website content.
2. Establish audience, conversion goals, visual direction and content model. Resolve material contradictions (e.g. ACF vs SCF, theme vs plugin, form provider). Use the [brief](templates/brief.md) and [route matrix](templates/route-matrix.md).
3. For an unapproved visual direction, produce a representative page or prototype and obtain approval before broad rollout unless the user explicitly authorizes a complete autonomous MVP. Routine choices within approved scope need no repeated checkpoints. High-risk security, data or external actions still require applicable authorization.
4. Establish tokens, shared chrome, templates, editable fields and reusable sections. For an existing backend, preserve it; do not replace it to suit a prototype. For a new backend, use the architecture specialist.
5. Implement every authorized route and state, not just the homepage. Connect actual data and services. Use clearly labeled isolated fixtures for missing integrations; never fake live payments, submissions, tracking, authorization or endorsements. Continue unrelated work when blocked.
6. Verify actual rendered pages against approved references and representative widths. Test editor changes, navigation, forms, empty/error/loading states, keyboard, reduced motion and performance. Use [acceptance checklist](references/acceptance.md). Fix observed defects within scope.
7. Deliver a compact handoff: local URL, routes, editor guide, setup, actual checks, assumptions, blockers and remaining configuration. No production publish implied.

Keep project-specific notes and client assets in the authorized project, never in shared skills. Do not require Figma or a design artifact when the brief and assets are sufficient.
