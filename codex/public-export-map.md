# Public Export Map

Updated: 2026-06-12
Status: template

## Purpose

This file describes what can be promoted from private or local sources into the public console after sanitization.

## Source Categories

| Public Area | Source Category | Notes |
|---|---|---|
| `team/` | Goals, roles, collaboration rules | Public facts only |
| `members/` | Member-approved public profiles | No private identity data |
| `roles/` | Unowned responsibilities | Not real people |
| `views/` | Current status summaries | Summarize only existing facts |
| `workstreams/` | Execution breakdown | Public tasks and interfaces |
| `handoffs/` | Requests and blockers | Public owner-to-owner context |
| `risks/` | Risk records | One risk per file |
| `decisions/` | Confirmed decisions | Date, rationale, impact |
| `evidence/` | Sanitized evidence | Repo-relative paths only |
| `codex/` | Automation and policy | No local paths or private cache |

## Promotion Rules

- Promote conclusions, not raw private content.
- Replace local paths with repository-relative paths or aliases.
- Replace private identities with member-approved public labels.
- Keep unconfirmed claims marked as pending.
- Add a decision record for major project changes.
