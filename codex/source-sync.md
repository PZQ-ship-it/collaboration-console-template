# Source Sync

Updated: 2026-06-12
Status: template

## Purpose

This file defines public synchronization rules for the activated project. It does not record local paths, private source locations, raw export locations, credentials, or local command history.

Private source paths and local sync logs belong in `codex/source-sync.local.md`.

## What To Sync

- Confirmed project goals and route changes.
- Public repository relationships and sync boundaries.
- Member-approved role and responsibility updates.
- Milestones and minimum deliverables.
- Risks and fallback plans.
- Cross-owner handoffs.
- Sanitized evidence manifests.
- Decisions with public rationale and impact.

## What Not To Sync

- Raw private documents or raw exports.
- Personal affairs or unrelated notes.
- Local absolute paths.
- Secrets, tokens, passwords, cookies, private endpoints, or credentials.
- Private member registration details.
- Unconfirmed inferences presented as facts.

## Suggested Workflow

1. Update the private or local source of truth if one exists.
2. Extract only the public collaboration summary.
3. Update `team/`, `workstreams/`, `decisions/`, `risks/`, or `handoffs/`.
4. Update `views/` from those facts.
5. Scan for private material before committing.

## Local Companion

- Use `codex/source-sync.local.md` for local source paths, commands, and sync logs.
- If it does not exist, create it from `codex/source-sync.local.template.md`.
- Do not copy local companion details into public files.
