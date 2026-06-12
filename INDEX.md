# Collaboration Console Public Index

Status: template
Updated: 2026-06-12

## Purpose

This file is the public path index for a generic collaboration console. It records repository-relative paths and public entry points only.

Do not write local absolute paths, private upstream paths, raw asset paths, secrets, credentials, personal identifiers, or private member context here. Use the ignored local companion files under `codex/` for local execution context.

## Core Files

- `README.md`: repository overview and quick start.
- `team/charter.md`: project mission and success criteria.
- `team/milestones.md`: milestone model.
- `team/contracts.md`: collaboration contract.
- `team/roster.md`: public member roster.
- `team/open-roles.md`: unowned role lines.
- `team/roles-and-capabilities.md`: responsibility map.
- `team/risk-redlines.md`: high-level risk boundaries.
- `members/`: real member workspaces.
- `members/README.md`: member registration workflow.
- `members/_template/`: new-member workspace template.
- `roles/`: open-role workspaces.
- `views/global.md`: global control view.
- `views/member-codex.md`: Codex maintenance view.
- `workstreams/`: execution workstream records.
- `handoffs/`: cross-owner handoff records.
- `risks/`: risk records.
- `decisions/`: decision records.
- `evidence/manifest.md`: public evidence registry.
- `codex/dual-layer-architecture.md`: public/local file architecture.
- `codex/identity-registration.md`: Codex-led registration workflow.
- `codex/local-index.local.template.md`: local path index template.
- `codex/runtime-requirements.md`: shareable runtime requirements.
- `codex/source-sync.md`: public source sync rules.
- `codex/repository-registry.md`: public repository registry.
- `codex/tag-contract.md`: public tag contract.
- `codex/pre-push-checklist.md`: publication checklist.

## Current Public Truth

- This repository is a template.
- No real project is active until `team/charter.md` and `views/global.md` are filled for a concrete project.
- No real members are registered except the reusable `codex` assistant workspace.
- No external repository relationship is assumed.
- No upstream private source is assumed.
- No evidence asset is assumed.

## Local Path Policy

- Public files use repository-relative paths only.
- Local absolute paths belong in `codex/local-index.local.md`.
- Raw evidence paths belong in `codex/evidence.local.md`.
- Machine-specific runtime details belong in `codex/runtime.local.md`.
- Private upstream sync notes belong in `codex/source-sync.local.md`.
- Local scan cache belongs in `codex/tag-scan-cache.local.md` or `.json`.

## Template Activation Checklist

- [ ] Replace placeholders with a concrete project name.
- [ ] Update `team/charter.md`.
- [ ] Update `team/milestones.md`.
- [ ] Register real members or open roles.
- [ ] Update `views/global.md`.
- [ ] Add at least one `workstreams/<id>.md` when execution starts.
- [ ] Add decisions and risks as they become real.
- [ ] Run the scan in `codex/pre-push-checklist.md`.
