# Troubleshooting

| Symptom | Check / action |
|---|---|
| Clone says destination exists | Inspect existing folder; preserve unrelated skills; clone elsewhere if nonempty |
| Authentication fails | Verify authorized GitHub account and private repo access; use credential manager or SSH |
| Wrong repository | Run git remote -v from skills folder |
| Pull blocked by local edits | Run git status --short; preserve changes and reconcile; no force reset |
| Skills missing | Check actual Claude home, folder names and SKILL.md frontmatter; restart session |
| Duplicate commands | Remove only obsolete framework copies after backup; keep unrelated plugins |
| Master cannot load specialist | Check sibling adf-wordpress-* directories and report missing file |
| Design link inaccessible | Use authorized export/screenshots; disclose missing artboards |
| Build/test fails | Check project runtime and isolated environment; after two failed approaches reassess |
| Deployment partial failure | Keep maintenance active; follow approved rollback, never blindly bring mixed artifacts online |

PowerShell diagnostics:
```powershell
Set-Location "$env:USERPROFILE\.claude\skills"
git status --short
git remote -v
Get-ChildItem -Directory adf-*
Test-Path .\adf-wordpress-mvp-build\SKILL.md
```
If using WSL, run diagnostics in that environment instead. Never share credentials or private logs. See [getting started](GETTING-STARTED.md).
