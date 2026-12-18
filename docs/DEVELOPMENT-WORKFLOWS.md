# Development workflows

Use the smallest workflow appropriate to risk. Discussion is not implementation approval.

| Task | Sequence | Gate |
|---|---|---|
| Small bug | bug-fix → targeted QA | Reproduction and regression |
| New feature | feature-plan → develop-feature → code-review → qa-testing | Approval for high-risk plan |
| Payment/auth | feature-plan → implementation → security-audit → independent-qa → release-check | Independent evidence before release |
| API change | contract-sync → implementation → parity-check → QA | Breaking change approval |
| Refactor | refactor → code-review → QA | Behavior preserved |
| Bulk data | database-review → live-data-change | Backup/dry run/apply approvals |
| Performance | performance-review → approved fix → remeasure | Comparable baseline |
| Release | release-check → separately approved deployment | Exact artifact and rollback |
| Resume work | handover → product-context if needed | Reconcile actual state |

Prefix every skill name above with /adf-. For example:

```text
/adf-feature-plan
Plan a new booking cancellation flow. Do not implement yet.
```

After approval, invoke /adf-develop-feature with the approved plan. Do not assume invoking a review skill fixes findings. Report actual test results, manual checks, independent review and provider verification separately. Respect project-specific test/build restrictions.

See [parallel agents](PARALLEL-AGENTS-GUIDE.md), [security](SECURITY-AUDIT-GUIDE.md) and [WordPress](WORDPRESS-GUIDE.md).
