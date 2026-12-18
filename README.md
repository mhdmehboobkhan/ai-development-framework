# AI Development Framework

29 reusable Claude Code skills for disciplined AI-assisted software engineering, including a five-lens security audit. The framework is derived from generalized practical engineering lessons; it contains no private project reports or client implementation details.

## Install

On Windows PowerShell, if your global skills directory does not exist:

```powershell
git clone https://github.com/mhdmehboobkhan/ai-development-framework.git "$env:USERPROFILE\.claude\skills"
```

If the directory exists and is empty, the same command works. If nonempty, preserve existing skills and clone elsewhere, then copy only the desired skill folders after checking for conflicts. Never clone over the entire .claude directory. Review and merge the root CLAUDE.md template into your personal global instructions separately. Restart Claude Code if needed and check available slash commands.

Update a direct clone with git pull from the skills directory. Review upstream changes before using them. Do not commit personal settings, credentials or client material.

## Skills

- [/adf-product-context](adf-product-context/SKILL.md) — Understand an unfamiliar repository or module before changes
- [/adf-feature-plan](adf-feature-plan/SKILL.md) — Plan medium or high-risk features without implementing
- [/adf-product-strategy](adf-product-strategy/SKILL.md) — Evaluate product ideas and priorities without coding
- [/adf-parallel-development](adf-parallel-development/SKILL.md) — Coordinate multiple development agents safely
- [/adf-develop-feature](adf-develop-feature/SKILL.md) — Implement explicitly requested features using existing conventions
- [/adf-bug-fix](adf-bug-fix/SKILL.md) — Diagnose and fix defects at their root cause
- [/adf-refactor](adf-refactor/SKILL.md) — Improve structure while preserving behavior
- [/adf-contract-sync](adf-contract-sync/SKILL.md) — Prevent API and client contract drift
- [/adf-parity-check](adf-parity-check/SKILL.md) — Find inconsistent implementations across related surfaces
- [/adf-code-review](adf-code-review/SKILL.md) — Review a diff for correctness and regressions
- [/adf-qa-testing](adf-qa-testing/SKILL.md) — Verify functionality and regressions with isolated test resources
- [/adf-independent-qa](adf-independent-qa/SKILL.md) — Perform fresh-context independent verification of high-risk work
- [/adf-ui-ux-review](adf-ui-ux-review/SKILL.md) — Review UI consistency, responsiveness and accessibility
- [/adf-convention-guard](adf-convention-guard/SKILL.md) — Convert repeated corrections into durable automated safeguards
- [/adf-database-review](adf-database-review/SKILL.md) — Review schema, migrations and data integrity
- [/adf-live-data-change](adf-live-data-change/SKILL.md) — Plan and safely execute authorized bulk or production data changes
- [/adf-performance-review](adf-performance-review/SKILL.md) — Investigate measured performance bottlenecks
- [/adf-release-check](adf-release-check/SKILL.md) — Assess release readiness without deploying
- [/adf-handover](adf-handover/SKILL.md) — Maintain concise current state and session continuity
- [/adf-laravel-development](adf-laravel-development/SKILL.md) — Apply version-aware Laravel and PHP conventions
- [/adf-nextjs-development](adf-nextjs-development/SKILL.md) — Apply version-aware Next.js React TypeScript and Tailwind conventions
- [/adf-nopcommerce-development](adf-nopcommerce-development/SKILL.md) — Maintain nopCommerce and ASP.NET Core applications safely
- [/adf-wordpress-development](adf-wordpress-development/SKILL.md) — Maintain WordPress Elementor and related CMS systems safely
- [/adf-webflow-development](adf-webflow-development/SKILL.md) — Maintain Webflow sites and integrations safely
- [/adf-security-audit](adf-security-audit/SKILL.md) — Five-lens security review.

- [/adf-deploy-iis-ftp](adf-deploy-iis-ftp/SKILL.md) — Approved IIS deployments using WinSCP.

- [/adf-wordpress-ui-design](adf-wordpress-ui-design/SKILL.md) — Bespoke visual design and review.
- [/adf-wordpress-architecture](adf-wordpress-architecture/SKILL.md) — Editable content models and theme architecture.
- [/adf-wordpress-mvp-build](adf-wordpress-mvp-build/SKILL.md) — Master workflow for direct, prototype, redesign, design and continue modes.

## WordPress quick start

Use `/adf-wordpress-mvp-build direct` with a business brief, or `prototype`, `redesign`, `design` or `continue` as appropriate. Figma is optional. The master reads specialist instructions explicitly. Private repository access requires authenticated Git.

## Upgrade from v1.0

All skill commands now use the adf- prefix. Update saved prompts and project instructions accordingly. Direct Git clones can pull the update; manually copied installations should remove only their old framework copies to avoid duplicates.

## Usage

Invoke skills explicitly, e.g. /adf-feature-plan, /adf-bug-fix or /adf-security-audit privacy. Skills are instructions, not permission enforcement or a guarantee of correctness. Use independent reviewers for high-risk work. Codex users can adapt the Markdown guidance to their own supported skill/instruction layout; automatic compatibility has not been tested.

## Workflow

Simple: inspect, change, targeted verification. Medium: reuse search, plan, implement, regression checks. High-risk: impact analysis, approval, isolated implementation, independent QA, release gate. No skill authorizes production actions by itself.

## License and contributions

See CONTRIBUTING.md and SECURITY.md. Only contribute material you have the right to share.
