# Source Sync

Updated: 2026-06-12
Status: template

## Purpose

This file defines public synchronization rules for the activated console. It does not record private local paths, private source locations, raw export locations, credentials, or local command history.

Private source paths and local sync logs belong in `codex/source-sync.local.md`.

## What To Sync

- Confirmed project goals and route changes.
- Public repository relationships and sync boundaries.
- `codex/project-map.md` entries for shareable execution routing.
- Member-approved role and responsibility updates.
- Tasks, milestones, and minimum deliverables.
- Risks and fallback plans.
- Cross-owner handoffs.
- Sanitized evidence manifests.
- Decisions with public rationale and impact.
- Reference summaries and source links when safe.

## What Not To Sync

- Raw private documents or raw exports.
- Personal affairs unrelated to the activated console.
- Private local paths.
- Secrets, tokens, passwords, cookies, private endpoints, or credentials.
- Private member registration details.
- Unconfirmed inferences presented as facts.

## Suggested Workflow

1. Update the private or local source of truth if one exists.
2. Extract only the public collaboration summary.
3. Route the result into `inbox/`, `tasks/`, `projects/`, `areas/`, `calendar/`, `references/`, `team/`, `decisions/`, `risks/`, or `handoffs/`.
4. Update `views/` from those facts.
5. Update `codex/project-map.md` if the work gains a stable execution entry.
6. Scan for private material before committing.

## Local Companion

- Use `codex/source-sync.local.md` for local source paths, commands, and sync logs.
- If it does not exist, create it from `codex/source-sync.local.template.md`.
- Do not copy local companion details into public files.
