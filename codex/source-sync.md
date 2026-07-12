# Source Sync

Updated: 2026-07-12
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
- Task-state changes with minimum evidence and report-useful work traces.
- Reusable workflow contracts and scripts after project-specific rules are removed.
- Reference summaries and source links when safe.

## What Not To Sync

- Raw private documents or raw exports.
- Personal affairs unrelated to the activated console.
- Private local paths.
- Secrets, tokens, passwords, cookies, private endpoints, or credentials.
- Private member registration details.
- Unconfirmed inferences presented as facts.
- Generated dashboard fixtures, UI build artifacts, or runtime data unless the activated console explicitly owns that frontend.

## Suggested Workflow

1. Update the private or local source of truth if one exists.
2. Extract only the public collaboration summary.
3. Route the result into `inbox/`, `tasks/`, `projects/`, `areas/`, `calendar/`, `references/`, `team/`, `decisions/`, `risks/`, or `handoffs/`.
4. Update task cards and work traces when state or reportable evidence changed.
5. Update `views/` from those facts.
6. Update `codex/project-map.md` if the work gains a stable execution entry.
7. Scan for private material before committing.

## Local Companion

- Use `codex/source-sync.local.md` for local source paths, commands, and sync logs.
- If it does not exist, create it from `codex/source-sync.local.template.md`.
- Do not copy local companion details into public files.
