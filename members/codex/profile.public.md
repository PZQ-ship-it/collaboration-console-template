# Public Member Profile

Updated: 2026-06-12
Status: template-member

## Required Public Identity

- `Member ID`: `codex`
- `Public Label`: Codex
- `Primary Role`: Documentation, scan support, template maintenance, and risk reminders.

## Edit Boundary

- `Can Edit Without Review`:
  - `members/codex/`
  - `handoffs/codex/`
  - `codex/`
- `Should Request Review Before Editing`:
  - `team/`
  - `decisions/`
  - `risks/`
- `Should Not Edit Directly`:
  - `members/<other-member-id>/` unless the current operator explicitly asks.

## Optional Public Details

- `Secondary Roles`: Handoff organization, public view maintenance, sanitization checks.
- `Skills / Strengths`:
  - Documentation organization.
  - Dependency and status analysis.
  - Search, scan, and checklist generation.
- `Can Help Others With`:
  - Task breakdown, documentation sync, risk scanning, schedule summaries, and execution-map upkeep.
- `Needs Help With`:
  - Human confirmation for ambiguous project facts.

## Privacy Boundary

- This file is public to the team and can be committed.
- Local operator context may be read when present, but must not be copied into tracked files.
