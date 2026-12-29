---
name: adf-security-audit
description: Conduct a five-lens defensive security audit or a targeted changed-area review.
disable-model-invocation: true
argument-hint: "[secrets|privacy|pre-deploy|business-logic|attacker|changes]"
---
# Security audit

Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

Read-only review by default. Establish authorized scope, environment and threat model. No intrusive live testing, security bypasses or automatic remediation. Use synthetic fixtures in isolated environments.

## Select lens
With no argument, cover all five. For changes, select relevant lenses from the actual diff and callers. Read only the applicable reference files:
- [Secrets and credentials](references/01-secrets.md)
- [Privacy and personal data](references/02-privacy.md)
- [Pre-deployment security](references/03-pre-deployment.md)
- [Deep business logic](references/04-business-logic.md)
- [Attacker-perspective review](references/05-attacker-perspective.md)

## Report and follow-up
Rank Critical/High/Medium/Low by impact and likelihood; distinguish confirmed, potential and unverified. Cite file/line and redacted evidence, explain impact, recommend remediation and retest. Report first; fix only after approval. Require independent verification for high-risk changes. Passing tests do not establish overall security. Use [report template](templates/audit-report.md).

## QA depth
For business-logic and attacker lenses, test role combinations, tenant/resource assignment, subscription gates, indirect disclosure via counts/search/notifications/exports, cached/signed links and job authorization. Exercise revoke/restore with old tabs and queued work; verify denied side effects and fresh recovery. Use isolated synthetic identities and bounded defensive checks.

## Trust boundaries and alternate actors
For relevant deployments map edge, reverse proxies, application and direct-origin reachability; verify which hop strips/sets forwarded headers and which addresses are trusted. Check client-IP attribution and rate-limit identity with bounded local synthetic probes; do not assume wildcard trust is safe or alter live proxy settings without approval. Review alternate authorized actors (staff/system/invite flows), exact route exceptions, old records and async jobs alongside denied paths. A potential finding remains open until topology and evidence establish impact.

## Session integrity
Map session readers/writers, middleware, background polls, authentication counters, challenge consumption, regeneration and revocation. Check whether stale whole-payload writes undo newer state or security decisions. Verify atomic limits and one-time transitions under concurrent requests, including shared cache across workers. Separate confirmed bypass, fail-closed disruption and potential data loss. Read ../adf-qa-testing/references/concurrent-requests.md; for Laravel consult ../adf-laravel-development/references/session-concurrency.md.
