# Collaboration Console Public Index

Status: template
Updated: 2026-06-12

## Purpose

This file is the public path index for a generic collaboration affairs platform. It records repository-relative paths and public entry points only.

Do not write private local paths, raw asset paths, secrets, credentials, sensitive personal identifiers, or private member context here. Use ignored local companion files under `codex/` for local execution context.

## Core Operating Buckets

- `inbox/`: unprocessed inputs, links, ideas, and requests.
- `tasks/`: actionable task pool across projects and areas.
- `projects/`: bounded projects with goals and end conditions.
- `areas/`: long-running responsibilities.
- `calendar/`: deadlines, schedules, reviews, and time views.
- `decisions/`: durable decisions and tradeoffs.
- `references/`: reusable materials, notes, and source context.
- `codex/project-map.md`: map from affairs/projects to execution environments.

## Collaboration Files

- `README.md`: repository overview and quick start.
- `team/charter.md`: mission and success criteria.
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
- `views/global.md`: global view.
- `views/member-codex.md`: Codex maintenance view.
- `workstreams/`: cross-cutting execution records or legacy single-project workstreams.
- `handoffs/`: cross-owner handoff records.
- `risks/`: risk records.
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
- It supports both single-person and team use.
- If exactly one human member is registered, that member can be treated as the default current operator.
- No real project is active until `projects/`, `team/charter.md`, or `views/global.md` are filled for a concrete use case.
- No real members are registered except the reusable `codex` assistant workspace.
- No external repository relationship is assumed.
- No upstream private source is assumed.
- No evidence asset is assumed.

## Local Path Policy

- Public files use repository-relative paths or intentionally public remote URLs.
- Local-only paths belong in `codex/local-index.local.md`.
- Raw evidence paths belong in `codex/evidence.local.md`.
- Machine-specific runtime details belong in `codex/runtime.local.md`.
- Private upstream sync notes belong in `codex/source-sync.local.md`.
- Local scan cache belongs in `codex/tag-scan-cache.local.md` or `.json`.

## Template Activation Checklist

- [ ] Register the first human with 3 questions or fewer.
- [ ] Decide whether this starts in single-person mode or team mode.
- [ ] Fill `codex/project-map.md` with the first execution entry.
- [ ] Capture unprocessed inputs in `inbox/`.
- [ ] Add at least one active `tasks/` item or `projects/<project-id>/`.
- [ ] Update `team/charter.md` only if shared mission context is needed.
- [ ] Add decisions and risks as they become real.
- [ ] Run the scan in `codex/pre-push-checklist.md`.
