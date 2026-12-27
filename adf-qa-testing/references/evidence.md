# Evidence and acceptance
Stable scenario IDs. Evidence levels: source review, component, API, database read-back, rendered page, browser interaction, browser transaction, multi-account journey, external verification, owner acceptance. Not interchangeable. Record actual tool/browser, role, fixture, revision, actions, expected/actual, persistence/denial, side effects, evidence path and cleanup.
Statuses: PASS (required evidence achieved), FAIL, PARTIAL, BLOCKED, NOT RUN, N/A (reason). Do not count retries, overlapping suites or viewports as unique requirements. Page counts are not transactional coverage. Separate simulated and real integration evidence.
Defects: severity, reproduction, expected/actual, affected roles/data, redacted evidence, root cause if established, fix authorization, regression and retest. High-risk fixes need fresh independent verification; self-review is not independent.
Acceptance requires applicable scenarios at agreed evidence level, unresolved risks dispositioned, no hidden skips, stable artifact and owner sign-off where required. Keep external credentials, legal/business decisions and release gates separate. Never promise exhaustive correctness.


## Closure and invalidation
A completed phase is not a passed scenario. Keep required evidence per scenario and a fix-to-retest queue. Browser-found defects remain PARTIAL until original browser reproduction passes on fixed artifact (or documented approved alternative). Record invalid runs separately with cause, affected scope and replacement run; never silently omit failed or overlapping runs. Reconcile totals from canonical inventory. Separate fresh-context same-family review from independent reviewer verification and self-retest.
