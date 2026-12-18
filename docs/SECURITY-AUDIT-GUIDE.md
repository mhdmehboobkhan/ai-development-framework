# Security audit guide

| Mode | Focus |
|---|---|
| no argument | All five lenses |
| secrets | Credentials, config, history and artifacts |
| privacy | Personal data, private resources and retention |
| pre-deploy | Production flags, dependencies, network and backups |
| business-logic | Authorization, financial invariants, state, retries and concurrency |
| attacker | Defensive trust-boundary and abuse-case review |
| changes | Relevant lenses for recent changes |


```text
/adf-security-audit business-logic
Review refund and cancellation flows. Use isolated synthetic fixtures. Report findings with severity, evidence and retest criteria. Do not fix yet.
```

Read-only by default. Confirm scope and environment; redact secrets. No intrusive live testing. Classify severity and confidence separately; report confirmed vs potential vs unverified. After approval, fix scoped findings, retest and use an independent reviewer for high-risk changes. Run release-check before release. Passing tests are not proof of overall security.

See [audit template](../adf-security-audit/templates/audit-report.md), [threat model](../adf-security-audit/templates/threat-model.md) and [tracker](../adf-security-audit/templates/remediation-tracker.md).
