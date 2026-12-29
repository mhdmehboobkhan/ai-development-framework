---
name: adf-laravel-development
description: Apply version-aware Laravel and PHP conventions.
disable-model-invocation: true
---
# adf-laravel-development

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Inspect installed version and project commands. Reuse domain services, validators, policies and existing API patterns. Keep transactions and authorization at correct boundaries; use constraints and explicit lock order where needed. Check queue context, after-commit semantics, worker reload requirements and test DB guards. Use project PHP runtime and targeted Pest/PHPUnit/static checks only when permitted.

## Output
Return implementation or review evidence and framework-specific caveats.

## QA depth
Test policy/service authorization on summaries, jobs and exports; transactional revision checks, after-commit events, queue retries and denied side effects.

## Session concurrency
For stateful authentication or session changes read [session concurrency](references/session-concurrency.md). Inspect installed framework behavior and effective runtime configuration. Storage driver changes alone do not guarantee locking. Protect security-critical counters and transitions atomically; preserve existing authorization and session lifecycle. Obtain approval before changing session architecture.
