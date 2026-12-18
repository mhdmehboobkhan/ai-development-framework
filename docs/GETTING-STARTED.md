# Getting started

## Windows PowerShell
Install Git and Claude Code using their official instructions. Check availability:
```powershell
git --version
claude --version
```
The repository is private; use your authorized GitHub account through Git Credential Manager or SSH. Do not paste tokens into prompts or clone URLs.

Check existing skills:
```powershell
$skills = Join-Path $env:USERPROFILE '.claude\skills'
Get-ChildItem -Force $skills -ErrorAction SilentlyContinue
```
If absent or empty:
```powershell
git clone https://github.com/mhdmehboobkhan/ai-development-framework.git "$skills"
```
If nonempty and not already this repository, preserve existing skills. Clone elsewhere and copy selected adf-* folders after checking conflicts; do not delete third-party skills. Never clone over .claude itself.

For an existing direct clone:
```powershell
Set-Location $skills
git remote -v
git status --short
git pull --ff-only
```
Stop on local changes or divergence; do not reset or force pull. For copied installations, update the separate clone and recopy only reviewed framework folders.

Review and merge the repository CLAUDE.md template into your existing personal global CLAUDE.md; do not overwrite it blindly. Restart Claude Code if needed, open a project and type /adf- to discover commands. Try /adf-product-context with a read-only task.

On macOS/Linux/WSL, use the actual home directory of the environment running Claude Code, typically ~/.claude/skills. Windows and WSL installations may be separate.

See [troubleshooting](TROUBLESHOOTING.md) if commands do not appear. Runtime discovery has not been independently tested here.
