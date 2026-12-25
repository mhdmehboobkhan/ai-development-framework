# Automatic scenario discovery
Derive cases from approved requirements and actual routes, forms, models, policies, contracts, settings, jobs, events, integrations and tests. Map each action to actors, resource, preconditions, valid/invalid transitions, expected response, persisted result and side effects. Prioritize money, private data, authorization, irreversible actions and shared components. Use boundaries, equivalence classes and pairwise combinations; exhaust critical permission/transition combinations where feasible.
- CRUD/lifecycle: create/edit/read/delete/archive/restore, draft/publish, approval/rejection, cancellation/expiry, invalid transitions, history, rollback.
- Forms: required/optional, invalid/boundary values, duplicate, correction after validation, pending save with newer edits, unsaved guard, double submit, timeout/retry, stale revision, reload/read-back.
- Identity: registration, verification, login/logout, recovery, MFA, invitation expiry/replay, session revocation, multiple workspaces.
- Authorization: owner/admin/restricted/custom/combined roles, tenant and resource scopes, assigned/unassigned, direct URLs/API, summaries/counts/search/autocomplete, exports/downloads, jobs and notifications. Denial must leave data and side effects unchanged.
- Dynamic access: open draft as A, revoke/reassign as B, attempt stale write while denied, restore access, attempt original draft again, reject stale revision, reload and prove fresh authorized write. Check old links, caches and current notifications.
- Concurrency: two tabs/users, simultaneous writes, duplicate events, locks, out-of-order responses, idempotency, partial failure and recovery.
- Billing: free/paid, activation, renewal, expiry, cancellation, failed payment, retry, upgrade/downgrade, limits and restricted roles; provider-confirmed state and no duplicate charges. Simulated evidence is not real provider evidence.
- Settings: inventory editable controls, record original value, test on/off and boundaries, save/reload, downstream UI/API/job effect, restricted access, restore and verify.
- Files: supported/invalid type and size, upload/retry, replace/remove, download, private access and expired links.
- Connected journeys: producer and recipient accounts, notifications, consent, assignment, response, clarification, withdrawal, revocation and downstream effects.
- Integrations: local capture, payload, signature, retry, timeout, replay, duplicate, ordering, revoked consent, no sensitive fields; external tests separately authorized.
- UI/accessibility: loading/empty/error/disabled/success, responsive widths, themes, keyboard, focus return, announcements, zoom, long names, dialogs, tables, localization/timezones.
- Data/performance: constraints, counts, pagination, filters, source accuracy, cache isolation, bounded query/latency checks; migration compatibility.
Define expected results before execution. Do not invent requirements; mark unresolved rules blocked and continue independent cases.
