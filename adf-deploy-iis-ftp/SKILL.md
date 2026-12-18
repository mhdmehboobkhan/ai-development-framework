---
name: adf-deploy-iis-ftp
description: Deploy committed ASP.NET or nopCommerce builds to IIS using WinSCP saved FTPS or SFTP sessions, incremental artifacts and explicit deployment approval.
disable-model-invocation: true
---
# Deploy IIS with WinSCP

## Safety
- Never request or expose passwords. Use a saved WinSCP session; do not use /ini=nul. Verify encrypted FTPS or SFTP and trusted certificate/host key; stop on plaintext FTP or trust errors.
- Explicit approval naming the target site is required before any upload, including dev. Live approval is separate. Confirm rollback artifacts and authorized backup arrangements before taking a site offline.
- Build only committed code in a clean detached worktree. Never push or merge implicitly. Never run shared SQL yourself. Startup migrations can mutate data: review and obtain explicit approval before deployment if applicable.
- Do not upload configuration, App_Data, customer content or secrets. Do not overwrite an existing app_offline.htm or interfere with another deployment.

## 1. Site configuration
Read the project's private site record: URL, saved session name, remote root, exact deployed commit, IIS hosting model, plugin paths, bundling, migration and rollback notes. Ask for missing values. Do not guess baseline or target. Keep site records outside the public skill repository.

## 2. Manifest
Run git diff --name-status baseline..target for the app root. Inspect additions, modifications, renames and deletions; report stale files, do not delete automatically. Stop for dependency, project, config, build or migration changes requiring coordinated publication. Map changed source to all affected published DLLs, plugin assemblies and dependencies. Copy views/assets only if the installed version serves them directly; otherwise use published artifacts. Include plugin manifests only after checking migration implications. List manual SQL in execution order.

## 3. Build
Use a unique temporary directory and git worktree add --detach <tmp>/src <commit>. Run dotnet publish <web.csproj> -c Release -o <tmp>/publish with the correct SolutionDir. Build changed plugins with the solution or explicit SolutionDir. Verify successful exit, artifact provenance, paths and dependency completeness. Respect project build policy.

## 4. Preflight
Use read-only WinSCP listing to confirm exact root, folders, permissions, existing maintenance marker and target identity. Create only missing folders in parent-first order. Confirm rollback copies of every affected artifact and compatible database recovery plan; obtain separate approval for any backup operation. Do not proceed if baseline, rollback or migration safety is unresolved.

## 5. Generate scripts
Run from PowerShell to avoid Git Bash path conversion:
```powershell
python -I "$env:USERPROFILE\.claude\skills\adf-deploy-iis-ftp\generate_winscp_scripts.py" --session "Saved session" --remote-root /site_root --out <new-temp-dir> --dlls <published-dll> --map "<local>=Plugins/Example/Example.dll"
```
Optional --files-from, --local-base, --strip-prefix and --mkdir support the original workflow. Inspect generated commands and manifest before execution. The helper only generates local files.

## 6. Upload
Run WinSCP.com /script=1-offline.txt; confirm maintenance marker and wait for IIS to release assemblies (often 15 seconds, verify rather than assume). Run 2-upload.txt with a private XML log; check exit code and per-file results against manifest. It intentionally leaves maintenance active. On failure, stop; restore the complete compatible prior artifact set under approved rollback or escalate. Never automatically bring a mixed build online. Run 3-online.txt only after complete transfer verification or verified rollback, and only if this deployment owns the marker.

## 7. Verify
Poll bounded health checks and login URL; check expected content, logs and changed workflows, not just HTTP 200. User signs in themselves for admin checks. Confirm startup migration outcomes if applicable. Report blocked or unverified checks.

## 8. Finish
Update private deployment record only after verified success; distinguish failed/partial deployment from last known good commit. Preserve logs and rollback material securely until accepted. Remove only the temporary worktree and files created by this task, without force if unexpected changes exist. Report files, revision, status, SQL steps (preview first) and limitations.
