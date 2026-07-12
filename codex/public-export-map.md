# Public Export Map

Updated: 2026-07-12
Status: template

## Purpose

This file describes what can be promoted from private or local sources into the public console after sanitization.

## Source Categories

| Public Area | Source Category | Notes |
|---|---|---|
| `inbox/` | Captured inputs | Safe summaries only |
| `tasks/` | Actionable work | Public owner/status/outcome |
| `projects/` | Bounded projects | Goals, public status, deliverables |
| `areas/` | Long-running responsibilities | Standards, recurring actions, watchlists |
| `calendar/` | Deadlines and reviews | Explicit dates, public commitments |
| `references/` | Source notes and reusable context | Prefer summaries and links |
| `reports/work-traces/` | Report-ready execution trace | No raw private logs or bulky artifacts |
| `team/` | Goals, roles, collaboration rules | Public facts only |
| `members/` | Member-approved public profiles | No private identity data |
| `roles/` | Unowned responsibilities | Not real people |
| `views/` | Current status summaries | Summarize only existing facts |
| `workstreams/` | Cross-cutting execution breakdown | Public tasks and interfaces |
| `handoffs/` | Requests and blockers | Public owner-to-owner context |
| `risks/` | Risk records | One risk per file |
| `decisions/` | Confirmed decisions | Date, rationale, impact |
| `evidence/` | Sanitized evidence | Repo-relative paths only |
| `codex/project-map.md` | Execution routing | No private local-only paths |
| `codex/` | Automation and policy | No private cache |
| `codex/workflows/` | Reusable contracts and scripts | Remove source-specific assumptions and data |

## Promotion Rules

- Promote conclusions, not raw private content.
- Replace private local paths with repository-relative paths, public remote URLs, or local aliases.
- Replace private identities with member-approved public labels.
- Keep unconfirmed claims marked as pending.
- Add a decision record for major project changes.
