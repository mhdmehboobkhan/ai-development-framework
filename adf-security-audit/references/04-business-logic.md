# Deep business logic

Map state transitions, authorization, monetary/points invariants, precision, idempotency, retries, concurrency, lock order, partial failures and reconciliation. Check server-side enforcement and adjacent permissions. Use isolated synthetic fixtures.

Record confirmed evidence separately from potential risks; include severity, affected boundary, impact, remediation and retest criteria.

## Dynamic authorization
In isolated authorized fixtures, test role/assignment/entitlement revocation and restoration while old forms remain open; reject stale writes, verify fresh recovery and no denied side effects. Inspect summaries, search, exports, notification links, signed downloads, cached responses and queued jobs. Verify current tenant/resource/consent at access and execution, including replay and concurrent transitions. No live intrusive testing.
