# Public Member Profile

Updated: YYYY-MM-DD
Status: draft

## Basic Identity

- `Member ID`: `<stable-id>`
- `Display Name`: `<name-or-nickname>`
- `Address Preference`: `<optional>`
- `Public Label`: `<how this member should appear in public views>`

## Role

- `Primary Role`: `<main role>`
- `Secondary Roles`: `<secondary roles>`
- `Primary Responsibilities`:
  - `<responsibility 1>`
  - `<responsibility 2>`
- `Support Responsibilities`:
  - `<support area 1>`

## Capability Profile

- `Skills / Strengths`:
  - `<skill 1>`
  - `<skill 2>`
- `Learning Goals`:
  - `<goal 1>`
- `Tools / Environments`:
  - `<tool or environment>`

## Capacity And Constraints

- `Available Time Window`: `<when this member can work>`
- `Expected Capacity`: `<hours or qualitative capacity>`
- `Constraints`:
  - `<constraint 1>`
- `Unavailable Periods`:
  - `<optional>`

## Collaboration Preferences

- `Preferred Handoff Style`: `<brief / checklist / issue / meeting>`
- `Preferred Update Frequency`: `<daily / when blocked / after milestone>`
- `Needs Help With`:
  - `<help area>`
- `Can Help Others With`:
  - `<help area>`

## Edit Permissions

- `Can Edit Without Review`:
  - `members/<member-id>/`
  - `handoffs/<member-id>/`
- `Should Request Review Before Editing`:
  - `team/`
  - `decisions/`
  - `risks/`
- `Should Not Edit Directly`:
  - `members/<other-member-id>/`

## Privacy Boundary

- This file is public to the team and can be committed.
- Do not write private contact details, personal secrets, private constraints, credentials, or sensitive identifiers here.
- Put local-only identity details in `registration.local.md`, `profile.private.md`, or `codex/current-operator.local.md`; these files are ignored by Git.

## Registration Checklist

- [ ] Folder renamed from `_template`.
- [ ] `Member ID` matches the folder name.
- [ ] Local `registration.local.md` created from `members/_template/registration.local.template.md`.
- [ ] `current.md` filled.
- [ ] `next-actions.md` filled.
- [ ] `team/roster.md` updated or handoff created.
- [ ] `team/roles-and-capabilities.md` updated or handoff created.
