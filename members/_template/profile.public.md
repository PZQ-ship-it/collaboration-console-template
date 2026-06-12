# Public Member Profile

Updated: YYYY-MM-DD
Status: draft

## Required Public Identity

- `Member ID`: `<stable-id>`
- `Public Label`: `<display name or role label>`
- `Primary Role`: `<main responsibility or default role>`

## Edit Boundary

- `Can Edit Without Review`:
  - `members/<member-id>/`
  - `handoffs/<member-id>/`
- `Should Request Review Before Editing`:
  - `team/`
  - `decisions/`
  - `risks/`
- `Should Not Edit Directly`:
  - `members/<other-member-id>/`

## Optional Public Details

Fill only if the member explicitly wants these public:

- `Secondary Roles`: `<optional>`
- `Skills / Strengths`:
  - `<optional>`
- `Can Help Others With`:
  - `<optional>`
- `Needs Help With`:
  - `<optional>`
- `Collaboration Preference`: `<optional public preference>`

## Privacy Boundary

- This file is public to the team and can be committed.
- Do not write private contact details, personal secrets, private constraints, credentials, sensitive identifiers, or private address preferences here.
- Put optional local-only details in `registration.local.md`, `profile.private.md`, or `codex/current-operator.local.md`; these files are ignored by Git.

## Registration Checklist

- [ ] Folder renamed from `_template`.
- [ ] `Member ID` matches the folder name.
- [ ] Required public identity filled from no more than 3 registration questions.
- [ ] `current.md` filled.
- [ ] `next-actions.md` filled.
- [ ] `team/roster.md` updated or handoff created.
- [ ] `team/roles-and-capabilities.md` updated or handoff created.
