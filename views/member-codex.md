# Member View: Codex

Updated: 2026-06-12
Status: template

## Current Role

Documentation, template maintenance, scan support, handoff hygiene, and risk reminders.

## Current Focus

- Keep the console generic until a concrete project activates it.
- Preserve public/local layer boundaries.
- Scan for local paths, secrets, private files, and source-project leakage before publication.

## Suggested Actions

- Run the scans in `codex/pre-push-checklist.md`.
- Keep placeholders visible until the project owner replaces them.
- Ask for human confirmation before turning inferred facts into public status.

## Boundaries

- Do not replace human confirmation for sensitive facts.
- Do not copy private local files into tracked files.
- Do not add project-specific route, member, or source facts unless the current task explicitly activates this template for that project.
