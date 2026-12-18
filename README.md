# AI Development Framework

26 reusable Claude Code skills for disciplined AI-assisted software engineering, including a five-lens security audit. The framework is derived from generalized practical engineering lessons; it contains no private project reports or client implementation details.

## Install

On Windows PowerShell, if your global skills directory does not exist:

```powershell
git clone https://github.com/mhdmehboobkhan/ai-development-framework.git "$env:USERPROFILE\.claude\skills"
```

If the directory exists and is empty, the same command works. If nonempty, preserve existing skills and clone elsewhere, then copy only the desired skill folders after checking for conflicts. Never clone over the entire .claude directory. Review and merge the root CLAUDE.md template into your personal global instructions separately. Restart Claude Code if needed and check available slash commands.

Update a direct clone with git pull from the skills directory. Review upstream changes before using them. Do not commit personal settings, credentials or client material.

## Skills

- [/product-context](product-context/SKILL.md) — Understand an unfamiliar repository or module before changes
- [/feature-plan](feature-plan/SKILL.md) — Plan medium or high-risk features without implementing
- [/product-strategy](product-strategy/SKILL.md) — Evaluate product ideas and priorities without coding
- [/parallel-development](parallel-development/SKILL.md) — Coordinate multiple development agents safely
- [/develop-feature](develop-feature/SKILL.md) — Implement explicitly requested features using existing conventions
- [/bug-fix](bug-fix/SKILL.md) — Diagnose and fix defects at their root cause
- [/refactor](refactor/SKILL.md) — Improve structure while preserving behavior
- [/contract-sync](contract-sync/SKILL.md) — Prevent API and client contract drift
- [/parity-check](parity-check/SKILL.md) — Find inconsistent implementations across related surfaces
- [/code-review](code-review/SKILL.md) — Review a diff for correctness and regressions
- [/qa-testing](qa-testing/SKILL.md) — Verify functionality and regressions with isolated test resources
- [/independent-qa](independent-qa/SKILL.md) — Perform fresh-context independent verification of high-risk work
- [/ui-ux-review](ui-ux-review/SKILL.md) — Review UI consistency, responsiveness and accessibility
- [/convention-guard](convention-guard/SKILL.md) — Convert repeated corrections into durable automated safeguards
- [/database-review](database-review/SKILL.md) — Review schema, migrations and data integrity
- [/live-data-change](live-data-change/SKILL.md) — Plan and safely execute authorized bulk or production data changes
- [/performance-review](performance-review/SKILL.md) — Investigate measured performance bottlenecks
- [/release-check](release-check/SKILL.md) — Assess release readiness without deploying
- [/handover](handover/SKILL.md) — Maintain concise current state and session continuity
- [/laravel-development](laravel-development/SKILL.md) — Apply version-aware Laravel and PHP conventions
- [/nextjs-development](nextjs-development/SKILL.md) — Apply version-aware Next.js React TypeScript and Tailwind conventions
- [/nopcommerce-development](nopcommerce-development/SKILL.md) — Maintain nopCommerce and ASP.NET Core applications safely
- [/wordpress-development](wordpress-development/SKILL.md) — Maintain WordPress Elementor and related CMS systems safely
- [/webflow-development](webflow-development/SKILL.md) — Maintain Webflow sites and integrations safely
- [/security-audit](security-audit/SKILL.md) — Five-lens security review.

- [/deploy-iis-ftp](deploy-iis-ftp/SKILL.md) — Approved IIS deployments using WinSCP.

## Usage

Invoke skills explicitly, e.g. /feature-plan, /bug-fix or /security-audit privacy. Skills are instructions, not permission enforcement or a guarantee of correctness. Use independent reviewers for high-risk work. Codex users can adapt the Markdown guidance to their own supported skill/instruction layout; automatic compatibility has not been tested.

## Workflow

Simple: inspect, change, targeted verification. Medium: reuse search, plan, implement, regression checks. High-risk: impact analysis, approval, isolated implementation, independent QA, release gate. No skill authorizes production actions by itself.

## License and contributions

See CONTRIBUTING.md and SECURITY.md. Only contribute material you have the right to share.
