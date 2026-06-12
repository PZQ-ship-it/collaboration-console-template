# Current Operator Local Context

Status: example
Tracked: yes

Copy this file to `codex/current-operator.local.md` only when explicit local operator context is needed. The `.local.md` file is ignored by Git and must not be committed.

In single-person mode, this file is optional: if exactly one human member is registered in `team/roster.md`, Codex may treat that member as the default operator.

## Current Operator

- `Member ID`: `<member-id from team/roster.md; open roles are not valid operators>`
- `Display Name`: `<optional local name>`
- `Session Started`: `YYYY-MM-DD HH:MM`

## Codex Operating Rules

- Treat this member as the current controller for this local session.
- Prefer editing `members/<member-id>/` for personal status updates.
- Use `handoffs/<target-id>/` for cross-member requests.
- Use `inbox/`, `tasks/`, `projects/`, `areas/`, `calendar/`, `decisions/`, `references/`, and `codex/project-map.md` for single-person affairs work.
- Do not copy private notes from this file into tracked files.

## Private Notes For Codex

- `<local-only instruction>`
