---
name: adf-nextjs-development
description: Apply version-aware Next.js React TypeScript and Tailwind conventions.
disable-model-invocation: true
---
# adf-nextjs-development

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Read installed version docs for changed APIs; inspect server/client boundaries and actual routing. Reuse typed API client, design tokens and formatters. Avoid build-time environment or tenant leakage, stale state and silent catches. Check runtime configuration, cache invalidation, uploads, accessibility and hydration. Use explicit business timezone and locale when applicable.

## Output
Return affected routes/components and permitted type, build and browser evidence.

## QA depth
Test hydrated forms, pending saves with newer edits, stale tabs, workspace changes, cache invalidation and error recovery. Verify real browser persistence.
