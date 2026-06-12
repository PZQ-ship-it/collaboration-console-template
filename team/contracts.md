# Collaboration Contracts

Updated: 2026-06-12
Status: template

## Working Rules

- Freeze the smallest useful loop before expanding scope.
- Every major claim should have evidence: a file, command, screenshot, log, decision, review, or manual confirmation.
- Define interfaces early enough that owners can work in parallel.
- If blocked for a meaningful period, write down the blocker, what was tried, and who can decide.
- Prefer one reviewable output per work session over vague progress.

## Write Rules

- `team/`: public facts and team rules.
- `members/<member-id>/`: that member's workspace.
- `members/_template/`: reusable member template, not an identity.
- `roles/<role-id>/`: unowned role workspace.
- `views/`: reader-facing summaries.
- `workstreams/`: execution records.
- `handoffs/`: requests, blockers, reminders, and cross-owner transfers.
- `risks/`: one risk per file.
- `decisions/`: one decision per file.

## Path Registration

- Public `INDEX.md` records repository-relative paths only.
- Local absolute paths, private upstream paths, raw asset paths, and machine-specific material go in `codex/local-index.local.md`.
- If the local index does not exist, create it from `codex/local-index.local.template.md`.
- Public files may refer to local resources by alias or sanitized description, not by actual path.

## Repository Ownership

- Repository owner, visibility, default branch, and permissions are project decisions.
- Before creating a repository, check `codex/repository-registry.md`.
- After creating a repository, record public metadata in `codex/repository-registry.md`.
- Write local checkout paths only in `codex/local-index.local.md`.
- Do not copy private repository content into this console; promote only sanitized summaries, evidence manifests, tasks, or decisions.

## Dual-Layer Registries

- Evidence public layer: `evidence/manifest.md`; local layer: `codex/evidence.local.md`.
- Runtime public layer: `codex/runtime-requirements.md`; local layer: `codex/runtime.local.md`.
- Source sync public layer: `codex/source-sync.md`; local layer: `codex/source-sync.local.md`.
- Tag scan public layer: `codex/tag-contract.md`; local layer: `codex/tag-scan-cache.local.md` or `.json`.
- Local layers are created from `.local.template.md` files, used for execution, and ignored by Git.
- Before promoting anything from local to public, remove private paths, personal details, raw logs, secrets, and unconfirmed claims.

## Identity Registration

- New users are registered through a Codex-led question flow.
- Codex first reads `codex/current-operator.local.md`; if there is no valid `member-id`, ask the current user.
- Codex checks `team/roster.md` and `members/<member-id>/registration.local.md`.
- If the member is not registered, create `members/<member-id>/` from `members/_template/`.
- Create `members/<member-id>/registration.local.md` from `members/_template/registration.local.template.md`; the instance file is ignored by Git.
- `member-id` should be stable, short, and not include phone numbers, student IDs, email addresses, or other sensitive identifiers.
- `profile.public.md` may contain only member-approved public role, responsibility, capability, constraint, and collaboration preference information.
- Open responsibilities belong in `team/open-roles.md`, not `team/roster.md`.

## Definition Of Done

A task is done when at least one of these is true:

- There is a working artifact and a reproduction path.
- There is a human-confirmed decision record.
- There is shareable evidence.
- There is a template or interface sufficient for the next owner.

## Escalation

- Unclear task: create or update `handoffs/<target>/`.
- Unclear dependency: update the relevant `workstreams/` record.
- Risk too high: update `risks/`.
- Route disagreement: add or update a `decisions/` record.
