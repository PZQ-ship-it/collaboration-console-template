# Collaboration Console Template

Status: template
Updated: 2026-06-12
Scope: generic team collaboration control console

## Role

This repository is a reusable collaboration console for short-cycle projects, student teams, hackathons, research prototypes, product spikes, and other work that needs a shared operating surface.

It keeps the useful mechanics from the original console: public/private layering, member registration, role placeholders, workstreams, handoffs, risks, decisions, evidence manifests, runtime notes, source sync rules, tag contracts, and repository registry.

It intentionally contains no source project facts, team facts, local paths, upstream documents, credentials, private contacts, or historical decisions from the original project.

## Quick Start

1. Rename or fork this repository for a new project.
2. Replace `<project-name>`, `<repo-owner>`, `<repo-name>`, `<member-id>`, and other placeholders.
3. Create `codex/current-operator.local.md` from `codex/current-operator.local.example.md` for the current operator.
4. Register real members through `members/_template/`.
5. Fill `team/charter.md`, `team/milestones.md`, `team/roles-and-capabilities.md`, and `views/global.md`.
6. Put concrete execution work into `workstreams/`, `handoffs/`, `risks/`, and `decisions/`.
7. Run the privacy scan from `codex/pre-push-checklist.md` before publishing.

## What This Template Preserves

- Public layer plus local-only layer.
- Identity gate for current operator and member workspaces.
- Local path index that never enters public files.
- Evidence, runtime, source sync, and tag-scan registries.
- Member roster and open-role separation.
- Workstream, handoff, risk, and decision records.
- Codex maintenance workspace.
- Pre-push checklist for privacy and project-name leakage.

## What This Template Does Not Include

- No project-specific strategy, schedule, rejection/acceptance status, or event history.
- No real member names, private constraints, registration files, or local operator files.
- No upstream document content, private repository paths, exported docs, local asset paths, logs, secrets, tokens, or API keys.
- No organization-specific GitHub migration plan.

## Entry Points

- `INDEX.md`: public path index and current truth.
- `team/charter.md`: project mission, goals, and non-goals.
- `team/milestones.md`: milestone and checkpoint model.
- `team/contracts.md`: collaboration rules and write boundaries.
- `team/roster.md`: public member roster.
- `team/open-roles.md`: roles not yet owned by real members.
- `team/roles-and-capabilities.md`: role ownership and responsibility map.
- `team/risk-redlines.md`: high-level risk boundaries.
- `views/global.md`: primary control view.
- `views/member-codex.md`: Codex maintenance view.
- `members/README.md`: member registration workflow.
- `members/_template/`: reusable member workspace template.
- `roles/README.md`: open-role workspace guide.
- `workstreams/README.md`: workstream record guide.
- `handoffs/README.md`: handoff record guide.
- `risks/README.md`: risk record guide.
- `decisions/README.md`: decision record guide.
- `evidence/manifest.md`: shareable evidence registry.
- `codex/dual-layer-architecture.md`: public/local architecture.
- `codex/repository-registry.md`: repository registry.
- `codex/runtime-requirements.md`: shareable runtime requirements.
- `codex/source-sync.md`: source sync policy.
- `codex/tag-contract.md`: public tag contract.
- `codex/pre-push-checklist.md`: publication checklist.

## Update Policy

- Facts belong in `team/`, `workstreams/`, `decisions/`, `risks/`, or `handoffs/`.
- `views/` summarizes existing facts; it should not create new facts.
- Member-private details stay in ignored local files.
- Local absolute paths stay in `codex/local-index.local.md`.
- Raw evidence paths stay in `codex/evidence.local.md`.
- Local runtime details stay in `codex/runtime.local.md`.
- Private upstream sync details stay in `codex/source-sync.local.md`.
- Tag scan cache stays in `codex/tag-scan-cache.local.md` or `.json`.
