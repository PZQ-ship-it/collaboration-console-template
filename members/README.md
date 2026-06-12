# Members

Updated: 2026-06-12

## Purpose

This directory stores public workspaces for real users of the console: profile, current focus, next actions, and optional logs.

Unowned responsibility lines belong in `roles/<role-id>/` and `team/open-roles.md`, not in `members/`.

Each registered member may have:

```text
members/<member-id>/
  README.md
  registration.local.md  # optional local-only file, ignored by Git
  profile.public.md
  current.md
  next-actions.md
  log/
```

## Registration Flow

Registration should take no more than 3 questions:

1. What `member-id` should this person use?
2. What public display name or role label should appear in team files? Answer "same as ID" if no separate label is needed.
3. What should Codex treat as this person's main responsibility or default role?

After those answers, Codex creates or updates:

- `members/<member-id>/profile.public.md`
- `members/<member-id>/current.md`
- `members/<member-id>/next-actions.md`
- `team/roster.md`
- `team/roles-and-capabilities.md`

Optional private preferences such as local nickname, time window, work style, or constraints may be added later to `members/<member-id>/registration.local.md`; they do not block registration.

## Single-Person Mode

If exactly one human member is registered in `team/roster.md`, Codex may treat that member as the current operator by default.

In single-person mode:

- `codex/current-operator.local.md` is optional.
- The console can be used like a personal affairs platform.
- It is fine to maintain `inbox/`, `tasks/`, `projects/`, `areas/`, `calendar/`, `decisions/`, `references/`, and `codex/project-map.md` directly.

Use `codex/current-operator.local.md` when multiple humans share the console, when a shared machine needs explicit context, or when the operator wants local-only notes.

## Member ID Rules

- Use a stable, short ID with no spaces.
- Prefer neutral English or pinyin IDs when public identity is uncertain.
- Do not use phone numbers, student IDs, email addresses, credentials, or sensitive identifiers.

## Edit Boundaries

- A member can maintain their own `members/<member-id>/` workspace.
- Cross-member requests go in `handoffs/<target-id>/`.
- Project or team facts belong in `team/`, `projects/`, `tasks/`, `decisions/`, or `risks/`.

## Local Private Files

Codex may read local private files when present, but they must remain ignored by Git:

- `codex/current-operator.local.md`: optional current-operator context.
- `members/<member-id>/registration.local.md`: optional private registration details.
- `members/<member-id>/profile.private.md`: optional private member profile.
- `members/<member-id>/private/`: optional private material.
