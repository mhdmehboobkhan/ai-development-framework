# Command cheatsheet

Open Claude Code in the project directory. Type the command and add your task. Commands are explicit; no command alone authorizes production actions.

| I want to… | Command |
|---|---|
| Joining an unfamiliar project or module | [`/adf-product-context`](../adf-product-context/SKILL.md) |
| Evaluating ideas or roadmap priorities | [`/adf-product-strategy`](../adf-product-strategy/SKILL.md) |
| Planning a medium or high-risk feature | [`/adf-feature-plan`](../adf-feature-plan/SKILL.md) |
| Coordinating multiple agents | [`/adf-parallel-development`](../adf-parallel-development/SKILL.md) |
| Implementing an explicitly requested feature | [`/adf-develop-feature`](../adf-develop-feature/SKILL.md) |
| Investigating a reproducible defect | [`/adf-bug-fix`](../adf-bug-fix/SKILL.md) |
| Improving structure without behavior changes | [`/adf-refactor`](../adf-refactor/SKILL.md) |
| Keeping API and consumers aligned | [`/adf-contract-sync`](../adf-contract-sync/SKILL.md) |
| Checking equivalent rules across surfaces | [`/adf-parity-check`](../adf-parity-check/SKILL.md) |
| Preventing recurring mistakes | [`/adf-convention-guard`](../adf-convention-guard/SKILL.md) |
| Reviewing changes before integration | [`/adf-code-review`](../adf-code-review/SKILL.md) |
| Verifying acceptance and regressions | [`/adf-qa-testing`](../adf-qa-testing/SKILL.md) |
| Obtaining fresh-context verification | [`/adf-independent-qa`](../adf-independent-qa/SKILL.md) |
| Reviewing existing interfaces across stacks | [`/adf-ui-ux-review`](../adf-ui-ux-review/SKILL.md) |
| Reviewing security comprehensively or by lens | [`/adf-security-audit`](../adf-security-audit/SKILL.md) |
| Reviewing schema and data integrity | [`/adf-database-review`](../adf-database-review/SKILL.md) |
| Planning authorized bulk or production changes | [`/adf-live-data-change`](../adf-live-data-change/SKILL.md) |
| Investigating measured bottlenecks | [`/adf-performance-review`](../adf-performance-review/SKILL.md) |
| Assessing readiness before deployment | [`/adf-release-check`](../adf-release-check/SKILL.md) |
| Deploying approved committed IIS artifacts | [`/adf-deploy-iis-ftp`](../adf-deploy-iis-ftp/SKILL.md) |
| Ending or resuming a work session | [`/adf-handover`](../adf-handover/SKILL.md) |
| Laravel/PHP implementation or review | [`/adf-laravel-development`](../adf-laravel-development/SKILL.md) |
| Next.js/React/TypeScript implementation or review | [`/adf-nextjs-development`](../adf-nextjs-development/SKILL.md) |
| nopCommerce/ASP.NET maintenance | [`/adf-nopcommerce-development`](../adf-nopcommerce-development/SKILL.md) |
| Maintaining existing WordPress sites | [`/adf-wordpress-development`](../adf-wordpress-development/SKILL.md) |
| Maintaining Webflow and integrations | [`/adf-webflow-development`](../adf-webflow-development/SKILL.md) |
| Creating or refining a bespoke visual direction | [`/adf-wordpress-ui-design`](../adf-wordpress-ui-design/SKILL.md) |
| Designing editable WordPress structure | [`/adf-wordpress-architecture`](../adf-wordpress-architecture/SKILL.md) |
| Coordinating a complete website | [`/adf-wordpress-mvp-build`](../adf-wordpress-mvp-build/SKILL.md) |

## Modes

Security: `/adf-security-audit` (all), `secrets`, `privacy`, `pre-deploy`, `business-logic`, `attacker`, `changes`.

WordPress MVP: `/adf-wordpress-mvp-build` (auto-select), `direct`, `prototype`, `redesign`, `design`, `continue`.

See [prompt examples](PROMPT-EXAMPLES.md) for copyable prompts.

## Risk-based QA and browser execution
Use `/adf-qa-testing full` for broad acceptance, `browser` for actual UI transactions, `permissions`, `concurrency`, `configuration`, `regression`, `quick`, or `continue` to resume. Default selects risk-appropriate coverage. Explicitly authorize test-and-fix if desired; otherwise report defects. The skill derives applicable scenarios, maintains a persistent coverage matrix, uses available authorized browser tooling and separates rendered pages, transactions, API tests and external verification. Browser tooling must be configured separately. See [QA skill](../adf-qa-testing/SKILL.md).
