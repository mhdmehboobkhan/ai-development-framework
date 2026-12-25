# AI Development Framework

29 reusable Claude Code skills for disciplined AI-assisted software engineering, including a five-lens security audit. The framework is derived from generalized practical engineering lessons; it contains no private project reports or client implementation details.

## Documentation

Start with the quick-reference guide or copy a ready-made prompt:

- [command cheatsheet](docs/COMMAND-CHEATSHEET.md)
- [skill reference](docs/SKILL-REFERENCE.md)
- [prompt examples](docs/PROMPT-EXAMPLES.md)
- [getting started](docs/GETTING-STARTED.md)
- [development workflows](docs/DEVELOPMENT-WORKFLOWS.md)
- [wordpress guide](docs/WORDPRESS-GUIDE.md)
- [security audit guide](docs/SECURITY-AUDIT-GUIDE.md)
- [parallel agents guide](docs/PARALLEL-AGENTS-GUIDE.md)
- [troubleshooting](docs/TROUBLESHOOTING.md)
- [faq](docs/FAQ.md)

## Install

On Windows PowerShell, if your global skills directory does not exist:

```powershell
git clone https://github.com/mhdmehboobkhan/ai-development-framework.git "$env:USERPROFILE\.claude\skills"
```

If the directory exists and is empty, the same command works. If nonempty, preserve existing skills and clone elsewhere, then copy only the desired skill folders after checking for conflicts. Never clone over the entire .claude directory. Review and merge the root CLAUDE.md template into your personal global instructions separately. Restart Claude Code if needed and check available slash commands.

Private repository access requires authenticated Git. Update a direct clone with git pull from the skills directory. Review upstream changes before using them. Do not commit personal settings, credentials or client material.

## Skill catalogue

All 29 skills are explicitly invoked. Click a skill to read its full instructions. Example arguments follow the slash command; they do not grant extra permissions.

### Discovery and planning

| Skill | When to use | Expected output | Example argument |
|---|---|---|---|
| [`/adf-product-context`](adf-product-context/SKILL.md) | Joining an unfamiliar project or module | Map stack, constraints, existing patterns and unresolved decisions; read-only | Map the checkout module before we change it. |
| [`/adf-product-strategy`](adf-product-strategy/SKILL.md) | Evaluating ideas or roadmap priorities | Compare options, assumptions, validation and trade-offs; no coding | Compare subscription and usage-based models. |
| [`/adf-feature-plan`](adf-feature-plan/SKILL.md) | Planning a medium or high-risk feature | Acceptance criteria, affected files, contracts, risks and test plan | Plan a refund workflow without implementing it. |
| [`/adf-parallel-development`](adf-parallel-development/SKILL.md) | Coordinating multiple agents | Ownership, contract freeze, isolated work and integration sequence | Split API and UI work without overlapping files. |

### Implementation and maintenance

| Skill | When to use | Expected output | Example argument |
|---|---|---|---|
| [`/adf-develop-feature`](adf-develop-feature/SKILL.md) | Implementing an explicitly requested feature | Scoped implementation, reuse and verification evidence | Implement the approved booking feature. |
| [`/adf-bug-fix`](adf-bug-fix/SKILL.md) | Investigating a reproducible defect | Root cause, minimal fix and regression evidence | Fix duplicate submissions on retry. |
| [`/adf-refactor`](adf-refactor/SKILL.md) | Improving structure without behavior changes | Scoped structural changes and equivalence checks | Extract duplicated validation without changing behavior. |
| [`/adf-contract-sync`](adf-contract-sync/SKILL.md) | Keeping API and consumers aligned | Schema/consumer diff and compatibility checks | Synchronize API response types with the frontend. |
| [`/adf-parity-check`](adf-parity-check/SKILL.md) | Checking equivalent rules across surfaces | Consumer matrix and confirmed inconsistencies | Compare admin and portal billing rules. |
| [`/adf-convention-guard`](adf-convention-guard/SKILL.md) | Preventing recurring mistakes | Scoped rule and proposed or approved automated guard | Prevent hardcoded translation strings from recurring. |

### Quality, security and operations

| Skill | When to use | Expected output | Example argument |
|---|---|---|---|
| [`/adf-code-review`](adf-code-review/SKILL.md) | Reviewing changes before integration | Severity-ranked findings with evidence; read-only by default | Review this diff for regressions and authorization gaps. |
| [`/adf-qa-testing`](adf-qa-testing/SKILL.md) | Verifying acceptance and regressions | Actual commands, results and unverified cases | Test the checkout flow in an isolated environment. |
| [`/adf-independent-qa`](adf-independent-qa/SKILL.md) | Obtaining fresh-context verification | Independent findings and retest status; self-review labeled if necessary | Independently verify the refund implementation. |
| [`/adf-ui-ux-review`](adf-ui-ux-review/SKILL.md) | Reviewing existing interfaces across stacks | Responsive, accessibility and consistency findings | Review the dashboard at phone and desktop widths. |
| [`/adf-security-audit`](adf-security-audit/SKILL.md) | Reviewing security comprehensively or by lens | Risk-ranked evidence and remediation recommendations | business-logic Review the payment lifecycle. |
| [`/adf-database-review`](adf-database-review/SKILL.md) | Reviewing schema and data integrity | Migration, constraints, concurrency and rollback risks | Review the new booking migration. |
| [`/adf-live-data-change`](adf-live-data-change/SKILL.md) | Planning authorized bulk or production changes | Dry-run counts, backup/rollback plan and read-back evidence | Plan a scoped URL replacement; do not apply yet. |
| [`/adf-performance-review`](adf-performance-review/SKILL.md) | Investigating measured bottlenecks | Baseline, evidence-ranked causes and remeasurement | Investigate slow product listing queries. |
| [`/adf-release-check`](adf-release-check/SKILL.md) | Assessing readiness before deployment | Go/no-go, blockers and rollback requirements | Check the staging build for production readiness. |
| [`/adf-deploy-iis-ftp`](adf-deploy-iis-ftp/SKILL.md) | Deploying approved committed IIS artifacts | WinSCP scripts, verified transfer and deployment report | Prepare an incremental staging deployment; wait for upload approval. |
| [`/adf-handover`](adf-handover/SKILL.md) | Ending or resuming a work session | Compact current state, evidence, blockers and next steps | Summarize current progress for the next agent. |

### Technology specialists

| Skill | When to use | Expected output | Example argument |
|---|---|---|---|
| [`/adf-laravel-development`](adf-laravel-development/SKILL.md) | Laravel/PHP implementation or review | Version-aware service, policy, transaction and test guidance | Review this Laravel queue job. |
| [`/adf-nextjs-development`](adf-nextjs-development/SKILL.md) | Next.js/React/TypeScript implementation or review | Routing, server/client boundaries, caching and UI checks | Fix stale data after a mutation. |
| [`/adf-nopcommerce-development`](adf-nopcommerce-development/SKILL.md) | nopCommerce/ASP.NET maintenance | Plugin, migration, locale and artifact checks | Review this plugin upgrade. |
| [`/adf-wordpress-development`](adf-wordpress-development/SKILL.md) | Maintaining existing WordPress sites | Hooks, plugins, Elementor, content safety and cache-aware verification | Investigate a WPForms plugin conflict. |
| [`/adf-webflow-development`](adf-webflow-development/SKILL.md) | Maintaining Webflow and integrations | Shared class/breakpoint, staging and CRM checks | Review a shared component before changing it. |

### WordPress website creation

| Skill | When to use | Expected output | Example argument |
|---|---|---|---|
| [`/adf-wordpress-ui-design`](adf-wordpress-ui-design/SKILL.md) | Creating or refining a bespoke visual direction | Tokens, composition, responsive design and visual review | Create a premium visual direction from this brief. |
| [`/adf-wordpress-architecture`](adf-wordpress-architecture/SKILL.md) | Designing editable WordPress structure | CPT/field map, templates, settings and migration plan | Plan ACF fields for this portfolio site. |
| [`/adf-wordpress-mvp-build`](adf-wordpress-mvp-build/SKILL.md) | Coordinating a complete website | Master workflow loading specialists, full route/state inventory and handoff | direct Build a site from this business brief. |

## Choosing related skills

| Situation | Start with | Difference |
|---|---|---|
| Unclear product direction | `/adf-product-strategy` | Product decisions, not implementation planning |
| Known feature, complex implementation | `/adf-feature-plan` | Technical plan before `/adf-develop-feature` |
| Broken behavior | `/adf-bug-fix` | Root cause and fix, unlike behavior-preserving refactor |
| API schema mismatch | `/adf-contract-sync` | Contract compatibility; parity-check compares business behavior across surfaces |
| Review a diff | `/adf-code-review` | Static/reasoned review; qa-testing executes permitted checks; independent-qa adds a separate reviewer |
| Existing WordPress issue | `/adf-wordpress-development` | Technical maintenance, not a new website |
| WordPress visual redesign only | `/adf-wordpress-ui-design` | Design specialist; ui-ux-review is general cross-stack review |
| WordPress editable backend | `/adf-wordpress-architecture` | Content model and templates, not visual direction |
| Complete WordPress site | `/adf-wordpress-mvp-build` | Master loads specialists explicitly; no need to invoke all four |
| Release readiness | `/adf-release-check` | Readiness assessment, not deployment authorization |

## Recommended workflows

- New feature: product-context (if unfamiliar) → feature-plan (if complex) → develop-feature → code-review → qa-testing → release-check when releasing.
- Bug: bug-fix → targeted qa-testing; convention-guard if the mistake recurs.
- High-risk payment/auth/data work: feature-plan → approved implementation → security-audit business-logic/attacker as applicable → independent-qa → release-check.
- Parallel work: parallel-development → contract-sync → implementation slices → integrated QA.
- New WordPress site: wordpress-mvp-build (master coordinates specialists and checks).
- Existing WordPress maintenance: wordpress-development plus bug-fix or relevant review as needed.
- Session transition: handover; keep current state concise.

These are suggested sequences, not mandatory rituals for trivial changes. Follow project-specific build/test and approval policies.

## Security audit modes

| Command | Scope |
|---|---|
| `/adf-security-audit` | All five lenses |
| `/adf-security-audit secrets` | Credentials and exposure |
| `/adf-security-audit privacy` | Personal data and private resources |
| `/adf-security-audit pre-deploy` | Production configuration and readiness |
| `/adf-security-audit business-logic` | Authorization, state, money, retries and concurrency |
| `/adf-security-audit attacker` | Defensive trust-boundary and abuse-case review |
| `/adf-security-audit changes` | Relevant lenses for recent changes |

Read-only by default; remediation and intrusive testing require appropriate authorization. Use isolated synthetic fixtures. Passing tests do not establish overall security.

## WordPress quick start

| Mode | Use when |
|---|---|
| `direct` | Brief/brand assets to a working WordPress reference page |
| `prototype` | Local HTML/CSS/JS visual prototype before theme implementation |
| `redesign` | Existing site needs analysis, migration and new visual direction |
| `design` | Approved Figma, Claude Design or exported artboards exist |
| `continue` | Resume an unfinished build |
| No mode | Master selects and explains the appropriate workflow |

Figma is optional. Example:

```text
/adf-wordpress-mvp-build direct
Client: [business]
Existing website: [optional URL]
Requirements: [brief]
Brand assets: [attachments]
Create a premium editable WordPress site. Present a working homepage for review before rolling out the remaining pages. Do not deploy.
```

For a complete autonomous MVP, explicitly authorize all intended routes and routine design decisions; production actions still need separate approval. Existing WordPress maintenance does not require the master skill.

## IIS deployment caution

The deployment helper generates local scripts only. Confirm encrypted saved session, exact baseline, target approval, rollback artifacts and migration implications. Verify every transfer before removing maintenance mode. Revised helper has not been validated against a real Windows/WinSCP/IIS environment; test on an authorized development site before live use.

## Upgrade from v1.0

All skill commands now use the adf- prefix. Update saved prompts and project instructions accordingly. Direct Git clones can pull the update; manually copied installations should remove only their old framework copies to avoid duplicates.

## Usage

Invoke skills explicitly, e.g. /adf-feature-plan, /adf-bug-fix or /adf-security-audit privacy. Skills are instructions, not permission enforcement or a guarantee of correctness. Use independent reviewers for high-risk work. Codex users can adapt the Markdown guidance to their own supported skill/instruction layout; automatic compatibility has not been tested.

## Workflow

Simple: inspect, change, targeted verification. Medium: reuse search, plan, implement, regression checks. High-risk: impact analysis, approval, isolated implementation, independent QA, release gate. No skill authorizes production actions by itself.

## License and contributions

See CONTRIBUTING.md and SECURITY.md. Only contribute material you have the right to share.

## Risk-based QA and browser execution
Use `/adf-qa-testing full` for broad acceptance, `browser` for actual UI transactions, `permissions`, `concurrency`, `configuration`, `regression`, `quick`, or `continue` to resume. Default selects risk-appropriate coverage. Explicitly authorize test-and-fix if desired; otherwise report defects. The skill derives applicable scenarios, maintains a persistent coverage matrix, uses available authorized browser tooling and separates rendered pages, transactions, API tests and external verification. Browser tooling must be configured separately. See [QA skill](adf-qa-testing/SKILL.md).
