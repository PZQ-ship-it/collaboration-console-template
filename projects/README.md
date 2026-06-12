# Projects

Updated: 2026-06-12
Status: template

## Purpose

Use this folder for bounded projects with goals, owners, deliverables, and end conditions.

This is the main addition that makes the console multi-project instead of a single-project board.

## Suggested Project Layout

```text
projects/<project-id>/
  INDEX.md
  brief.md
  workstreams.md
  next-actions.md
  risk-register.md
  source-map.md
  deliverables.md
```

Use fewer files for small projects. A one-person project can start with only `INDEX.md` and `next-actions.md`.

## Project Index Shape

```markdown
# <Project Name>

Updated: YYYY-MM-DD
Status: active | paused | archived
Owner: <member-id or role-id>

## Goal

<goal and end condition>

## Current Priority

- <priority>

## Links

- Execution map: `codex/project-map.md`
- Tasks: `tasks/`
- Decisions: `decisions/`
- References: `references/`
```
