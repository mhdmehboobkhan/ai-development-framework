# Parallel agents and independent QA

Use two or three agents by default only when work is separable. A coordinator owns requirements, contract freeze and integration. Assign disjoint files, worktrees and isolated stack/database/port resources. Do not share mutable test DBs or kill other agents' processes.


```text
/adf-parallel-development
Plan API and UI implementation in separate worktrees. Freeze the contract first, assign file ownership and define integration checks. Do not merge yet.
```

Give each agent its exact scope and contract. Serialize shared tests and freeze source at gates. Inspect combined diff before integration. For independent QA, give a separate Claude or Codex session requirements and code without implementer conclusions:

```text
/adf-independent-qa
Independently verify the approved booking feature against these acceptance criteria. Stay read-only on product source; report reproducible defects and actual checks.
```

If no separate reviewer is available, label the result self-review. Codex can adapt the Markdown guidance; automatic cross-agent orchestration and Codex skill compatibility are not established by this repository. Keep handovers short and avoid unnecessary context duplication.
