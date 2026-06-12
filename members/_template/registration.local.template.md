# Local Member Registration Template

Updated: YYYY-MM-DD
Status: local-only template

Copy this file to `members/<member-id>/registration.local.md`.
The copied file is ignored by Git and must not be committed.
Do not commit copied template files under member directories; the tracked template should remain here under `members/_template/`.

Codex should create and fill the copied file through a short interview. The member only needs to answer Codex questions.

## Required Public Projection

These fields may be copied into public files after the member confirms them.

- `Member ID`: `<stable-id>`
- `Public Label`: `<team-facing label>`
- `Primary Role`: `<main role>`
- `Primary Responsibilities`:
  - `<responsibility 1>`
  - `<responsibility 2>`
- `Can Edit Without Review`:
  - `members/<member-id>/`
  - `handoffs/<member-id>/`

## Local Operator Context

These fields help Codex understand who is operating, but they stay local unless explicitly approved.

- `Display Name Or Nickname`: `<local answer>`
- `Preferred Address`: `<local answer>`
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
