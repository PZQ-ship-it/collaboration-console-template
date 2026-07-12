# Pre-Push Checklist

Updated: 2026-07-12
Status: template

## Required Checks

- [ ] Confirm this repository has its own `.git` history or intended remote.
- [ ] Confirm parent workspaces ignore this repository if it lives inside another repo.
- [ ] Confirm the registration docs still require no more than 3 questions.
- [ ] Confirm single-person mode does not require `codex/current-operator.local.md`.
- [ ] Confirm `codex/project-map.md` has no private local-only paths unless the repository intentionally allows them.
- [ ] Scan for local absolute paths, tokens, secrets, credentials, and copied raw sources.
- [ ] Scan for source-project names or historical project facts if this template was forked from another console.
- [ ] Confirm public-facing files use neutral owner labels unless real member names are intentionally approved.
- [ ] Confirm assets are sanitized copies, not raw private source dumps.
- [ ] Confirm `tasks/graph/*.md` contains no source-instance task data in a reusable template.
- [ ] Confirm `reports/work-traces/` contains no source-instance traces or raw logs.
- [ ] Confirm workflow scripts contain no project-specific IDs, names, or inference branches.
- [ ] If frontend support is intentionally excluded, scan for dashboard/UI runtime files and references.
- [ ] Confirm `codex/current-operator.local.md` is not tracked.
- [ ] Confirm `codex/local-index.local.md` is not tracked.
- [ ] Confirm `codex/evidence.local.md`, `codex/runtime.local.md`, `codex/source-sync.local.md`, and `codex/tag-scan-cache.local.*` are not tracked.
- [ ] Confirm no `members/*/registration.local.md`, `members/*/profile.private.md`, or `members/*/private/` files are tracked outside approved templates/examples.
- [ ] Confirm `git status --short --branch` is clean before pushing.

## Sanitization Scan

Run from this repo root:

```powershell
rg -n -o "([A-Za-z]:\\\\|sk-[A-Za-z0-9]{20,}|password\\s*[:=]|token\\s*[:=]|secret\\s*[:=]|cookie\\s*[:=]|api[_-]?key\\s*[:=])" .
```

Expected result: no sensitive matches. The checklist itself may match the search pattern because it documents forbidden terms; review any matches manually.

## Template Leakage Scan

If the template was derived from a project-specific console, add that project's names and repository owners to a one-off scan before public release.

Example shape:

```powershell
rg -n "<project-name-regex>|<org-name-regex>|<repo-name-regex>|<event-name-regex>" .
```

Expected result: no matches outside the intentional scan command.

## Workflow Smoke Check

If task workflows or the scanner changed, create temporary task fixtures outside the repository and run:

```powershell
python codex/workflows/scripts/task_graph_scan.py `
  --tasks-dir <fixture-dir> `
  --output <temporary-report> `
  --classification-review-output <temporary-review> `
  --today 2026-01-01
```

Check that valid dependencies pass, missing dependencies fail, and no temporary fixture or generated report remains in the repository.

## Suggested Public Repo Setup

After human confirmation of the remote name:

```powershell
git init
git add .
git commit -m "Initial generic collaboration affairs platform"
gh repo create <owner>/<repo> --public --source . --remote origin --push
```

If the remote already exists:

```powershell
git remote add origin https://github.com/<owner>/<repo>.git
git push -u origin main
```
