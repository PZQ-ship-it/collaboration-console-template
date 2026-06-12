# Local Member Registration Template

Updated: YYYY-MM-DD
Status: local-only template

Copy this file to `members/<member-id>/registration.local.md` only if local/private context is useful.
The copied file is ignored by Git and must not be committed.

Public registration should already be complete after at most 3 questions:

1. `member-id`
2. public display name or role label
3. main responsibility or default role

## Required Public Projection

These fields may be copied into public files after the member confirms them.

- `Member ID`: `<stable-id>`
- `Public Label`: `<team-facing label>`
- `Primary Role`: `<main responsibility or default role>`

## Optional Local Context

These fields help Codex understand local context, but they stay local unless explicitly approved.

- `Optional Local Notes`: `<local answer>`
- `Current Work Focus`: `<local answer>`
- `Available Time Window`: `<local answer>`
- `Expected Capacity`: `<local answer>`
- `Collaboration Preference`: `<local answer>`
- `Sensitive Constraints`: `<local answer or none>`

## Codex Registration Notes

- `Created By`: Codex
- `Created From Template`: `members/_template/registration.local.template.md`
- `Public Files Updated`:
  - [ ] `members/<member-id>/profile.public.md`
  - [ ] `members/<member-id>/current.md`
  - [ ] `members/<member-id>/next-actions.md`
  - [ ] `team/roster.md`
  - [ ] `team/roles-and-capabilities.md`

## Privacy Boundary

- Do not stage or commit this copied file.
- Do not copy private answers into public files.
- Do not use phone numbers, student IDs, email addresses, tokens, passwords, or raw private exports as `member-id`.
- If unsure whether a field is public, ask before publishing it.
