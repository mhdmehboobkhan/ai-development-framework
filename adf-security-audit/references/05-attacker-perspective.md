# Attacker-perspective review

Review trust boundaries, direct routes, object ownership, session lifecycle, injection, uploads, SSRF, replay, rate limits and cross-tenant access. Use bounded non-destructive checks in explicitly authorized isolated environments. Do not exploit live systems or access real user data.

Record confirmed evidence separately from potential risks; include severity, affected boundary, impact, remediation and retest criteria.

## Dynamic authorization
In isolated authorized fixtures, test role/assignment/entitlement revocation and restoration while old forms remain open; reject stale writes, verify fresh recovery and no denied side effects. Inspect summaries, search, exports, notification links, signed downloads, cached responses and queued jobs. Verify current tenant/resource/consent at access and execution, including replay and concurrent transitions. No live intrusive testing.
