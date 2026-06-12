# Local Path Index Template

Updated: YYYY-MM-DD
Status: local-only template

Copy this file to `codex/local-index.local.md`.
The copied file is ignored by Git and must not be committed.

This file lets Codex remember local paths without putting those paths into public repository files.

## Rules

- Public files may reference repository-relative paths, public remote URLs, or intentionally shared execution entries in `codex/project-map.md`.
- Private local absolute paths belong here, not in `INDEX.md`, `README.md`, `team/`, `members/`, `views/`, `workstreams/`, `handoffs/`, `risks/`, `decisions/`, `tasks/`, `projects/`, `areas/`, `calendar/`, or `references/`.
- Use stable aliases so public files can say "see local alias `<alias>`" without exposing the path.
- Do not store secrets, tokens, passwords, cookies, or private raw exports here.
- If a path points to private material, describe only the minimum purpose Codex needs.

## Current Checkout

- `console`: `<absolute path to this checkout>`

## Local Source Aliases

| Alias | Kind | Local Path | Public Replacement | Notes |
|---|---|---|---|---|
| `<alias>` | `<repo/file/folder/asset>` | `<absolute local path>` | `<repo-relative path or public summary>` | `<local-only notes>` |

## Common Uses

- Upstream private planning workspace.
- Local asset staging folders.
- Local generated images, PDFs, logs, videos, or screenshots before sanitization.
- Related repositories that should not be written into the public index.
- Machine-specific versions of execution entries listed publicly in `codex/project-map.md`.

## Codex Checklist

- [ ] This file is ignored by Git.
- [ ] No local absolute paths were copied into public files.
- [ ] Any public reference uses a repo-relative path, stable alias, or sanitized summary.
