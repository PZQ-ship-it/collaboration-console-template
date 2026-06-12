# Codex Identity Registration Procedure

Updated: 2026-06-12
Status: active

## Purpose

This procedure explains how Codex registers a user in this console without turning registration into a long interview.

Registration is public-first and should take no more than 3 questions. Private preferences are optional and can be added later.

## Operator Gate

Before editing member-specific files, Codex determines the current operator:

1. If `codex/current-operator.local.md` exists and has a valid `Member ID`, use it.
2. Otherwise, inspect `team/roster.md`.
3. If exactly one human member is registered, use that member by default.
4. If multiple human members are registered and no local operator is set, ask for the current `member-id`.
5. Open roles in `team/open-roles.md` are not valid operators.

## Registration Interview

Ask at most these 3 questions:

1. What `member-id` should this person use?
2. What public display name or role label should appear in team files?
3. What is this person's main responsibility or default role?

Do not ask a separate "preferred address" question. If a user cares about address style, record it later as optional local/private context.

Do not ask for phone numbers, student IDs, email addresses, passwords, tokens, private relationship labels, or other sensitive identifiers.

## File Creation

For a new member, Codex:

1. Creates `members/<member-id>/` from `members/_template/`.
2. Updates public fields in:
   - `members/<member-id>/profile.public.md`
   - `members/<member-id>/current.md`
   - `members/<member-id>/next-actions.md`
   - `team/roster.md`
   - `team/roles-and-capabilities.md`
3. Optionally creates `members/<member-id>/registration.local.md` from `members/_template/registration.local.template.md` only when local/private preferences are needed.
4. Confirms any local registration file is ignored by Git.

## Public Fields

Public registration should capture only:

- `member-id`
- public display name or role label
- main responsibility or default role
- public edit boundary if needed

Everything else is optional and local-only.

## Single-Person Mode

When there is exactly one human member:

- Codex can proceed without `codex/current-operator.local.md`.
- The single human member is the default owner for personal inbox/tasks/projects unless a file states otherwise.
- This console can act as a personal affairs platform while still retaining team-ready structure.

## Commit Boundary

Can be committed:

- `members/_template/registration.local.template.md`
- `team/open-roles.md`
- `roles/<role-id>/profile.public.md`
- `roles/<role-id>/current.md`
- `roles/<role-id>/next-actions.md`
- `members/<member-id>/profile.public.md`
- `members/<member-id>/current.md`
- `members/<member-id>/next-actions.md`
- `team/roster.md`
- `team/roles-and-capabilities.md`

Must not be committed:

- `codex/current-operator.local.md`
- `members/<member-id>/registration.local.md`
- `members/<member-id>/registration.private.md`
- `members/<member-id>/profile.private.md`
- `members/<member-id>/private/`

Verification:

```powershell
git check-ignore -v codex/current-operator.local.md members/<member-id>/registration.local.md
git status --short --ignored
```
