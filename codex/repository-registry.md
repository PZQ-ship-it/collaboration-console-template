# Repository Registry

Updated: 2026-06-12
Status: template

## Purpose

This file records public repository relationships for the activated project. It may include GitHub owner/name, URL, visibility, default branch, public role, and sync boundary.

Do not write local checkout paths here. Put local paths in `codex/local-index.local.md`.

## Registered Repositories

| Alias | Repository | Visibility | Default Branch | Role | Sync Notes |
|---|---|---|---|---|---|
| `console` | `<https://github.com/<owner>/<repo>>` | `<public/private/internal>` | `<main>` | Collaboration console | Current repository after activation |

## Permission Model

- Define repository owner and visibility before publishing.
- Keep permission notes public and role-based.
- Do not record private emails, tokens, invitations, or billing details.
- If a repository moves or forks, update public URL metadata here and local remotes in the local checkout.

## Rules

- Public repository URLs can be recorded here.
- Local checkout paths belong in `codex/local-index.local.md`.
- Private source content must not be copied into this console.
- Promote only sanitized summaries, evidence manifests, tasks, and decisions.
