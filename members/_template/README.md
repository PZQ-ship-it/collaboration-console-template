# Member: <display-name>

Updated: YYYY-MM-DD

## Role

<one-line role>

## Files

- `profile.public.md`: required public member profile and edit boundary.
- `current.md`: current status.
- `next-actions.md`: current next actions.
- `registration.local.template.md`: optional local registration template; Codex may copy it to ignored `registration.local.md`.
- `registration.local.md`: optional local identity/context file, ignored by Git.
- `profile.private.md`: optional private member profile, ignored by Git.
- `log/`: process notes.

## First-Time Setup

Registration should take no more than 3 questions:

1. What `member-id` should this person use?
2. What public display name or role label should appear in team files?
3. What is this person's main responsibility or default role?

Codex then creates public member files in `members/<member-id>/` from this folder and updates `team/roster.md` and `team/roles-and-capabilities.md`.

Optional local preferences can be added later to `registration.local.md`.
