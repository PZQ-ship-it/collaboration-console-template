# Repository Registry

Updated: 2026-06-12
Status: template

## Purpose

This file records public repository relationships for the activated console and its projects. It may include owner/name, URL, visibility, default branch, public role, and sync boundary.

Use `codex/project-map.md` to connect repository entries to affairs, projects, paths, and commands. Put private local checkout paths in `codex/local-index.local.md`.

## Registered Repositories

| Alias | Repository | Visibility | Default Branch | Role | Sync Notes |
|---|---|---|---|---|---|
| `console` | `<https://github.com/<owner>/<repo>>` | `<public/private/internal>` | `<main>` | Affairs console | Current repository after activation |
| `<project-alias>` | `<remote URL>` | `<visibility>` | `<branch>` | `<project/source/tool>` | `<sync boundary>` |

## Permission Model

- Define repository owner and visibility before publishing.
- Keep permission notes public and role-based.
- Do not record private emails, tokens, invitations, or billing details.
- If a repository moves or forks, update public URL metadata here and local remotes in the local checkout.

## Rules

- Public repository URLs can be recorded here.
- `codex/project-map.md` records how repositories map to affairs and execution commands.
- Private local checkout paths belong in `codex/local-index.local.md`.
- Private source content must not be copied into this console.
- Promote only sanitized summaries, evidence manifests, tasks, and decisions.
