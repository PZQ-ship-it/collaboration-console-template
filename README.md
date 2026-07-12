# Collaboration Console Template

Status: template
Updated: 2026-07-12
Scope: generic collaboration affairs platform

## Role

This repository is a reusable collaboration affairs platform. It can serve a single person, a small team, or a multi-project group.

It keeps the useful mechanics from the original console: public/private layering, lightweight member registration, role placeholders, multi-project routing, machine-readable task graphs, human/AI workload routing, report-ready work traces, long-running AI writeback, handoffs, risks, decisions, evidence manifests, runtime notes, source sync rules, tool routing, skill storage sync, tag contracts, and repository registry.

It intentionally contains no source project facts, team facts, local paths, upstream documents, credentials, private contacts, or historical decisions from the original project.

## Quick Start

1. Rename or fork this repository.
2. Register the first human member with no more than 3 questions: `member-id`, public display label, and main responsibility.
3. If there is only one human member, use single-person mode: `codex/current-operator.local.md` is optional.
4. Use `inbox/`, `tasks/`, `projects/`, `areas/`, `calendar/`, `decisions/`, `references/`, and `codex/project-map.md` as the main operating surface.
5. Fill `team/charter.md`, `team/milestones.md`, `team/roles-and-capabilities.md`, and `views/global.md` when team-level coordination matters.
6. Put concrete execution work into `tasks/`, `projects/`, `workstreams/`, `handoffs/`, `risks/`, and `decisions/`.
7. For cross-session work, create a task from `tasks/task.template.md` and maintain a trace under `reports/work-traces/`.
8. Run the privacy scan from `codex/pre-push-checklist.md` before publishing.

## Modes

### Single-Person Mode

If exactly one human member is registered in `team/roster.md`, Codex treats that member as the default current operator.

This mode is intended to replace a personal affairs repo:

- `inbox/`: capture.
- `tasks/`: actionable work.
- `projects/`: bounded projects.
- `areas/`: long-running responsibilities.
- `calendar/`: deadlines and reviews.
- `decisions/`: durable decisions.
- `references/`: reusable context.
- `codex/project-map.md`: execution routing.

### Team Mode

When multiple humans are registered, use explicit owners, `handoffs/`, `team/open-roles.md`, and optional `codex/current-operator.local.md` to prevent identity confusion.

## What This Template Preserves

- Public layer plus local-only layer.
- Simple member registration with at most 3 questions.
- Single-person default operator behavior.
- Multi-project affairs buckets.
- Execution map from affairs to real repositories, paths, and commands.
- Local path index that never enters public files.
- Evidence, runtime, source sync, and tag-scan registries.
- Member roster and open-role separation.
- Workstream, handoff, risk, and decision records.
- Task-state, evidence, dependency, and workload contracts.
- A dependency-free task graph scanner with generated action views.
- Report-ready work traces and a generic status-update template.
- Long-running AI writeback and reusable skill synchronization contracts.
- A public tool-routing registry with local-only execution details.
- Codex maintenance workspace.
- Pre-push checklist for privacy and project-name leakage.

## What This Template Does Not Include

- No project-specific strategy, schedule, rejection/acceptance status, or event history.
- No real member names, private constraints, registration files, or local operator files.
- No upstream document content, private repository paths, exported docs, local asset paths, logs, secrets, tokens, or API keys.
- No organization-specific GitHub migration plan.
- No dashboard, frontend runtime, daily-snapshot generator, schedule fixture, or UI-specific schema.

## Entry Points

- `INDEX.md`: public path index and current truth.
- `inbox/`: unprocessed inputs.
- `tasks/`: actionable task pool.
- `tasks/task.template.md`: machine-readable task template.
- `reports/`: work traces and status-update templates.
- `projects/`: bounded projects.
- `areas/`: long-running responsibilities.
- `calendar/`: deadlines, schedules, and reviews.
- `references/`: reusable context and source notes.
- `team/charter.md`: team or platform mission, goals, and non-goals.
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
- `workstreams/README.md`: cross-cutting or legacy workstream guide.
- `handoffs/README.md`: handoff record guide.
- `risks/README.md`: risk record guide.
- `decisions/README.md`: decision record guide.
- `evidence/manifest.md`: shareable evidence registry.
- `codex/project-map.md`: execution environment map.
- `codex/dual-layer-architecture.md`: public/local architecture.
- `codex/repository-registry.md`: repository registry.
- `codex/runtime-requirements.md`: shareable runtime requirements.
- `codex/source-sync.md`: source sync policy.
- `codex/tag-contract.md`: public tag contract.
- `codex/tool-registry.md`: approved tool and skill routing template.
- `codex/workflows/`: task state, workload, trace, long-running AI, and skill sync contracts.
- `codex/workflows/scripts/task_graph_scan.py`: task graph validator and view generator.
- `codex/pre-push-checklist.md`: publication checklist.

## Update Policy

- New inputs start in `inbox/` unless their destination is obvious.
- Concrete next actions belong in `tasks/`, project folders, or member workspaces.
- Bounded efforts belong in `projects/`.
- Long-running responsibilities belong in `areas/`.
- Time-bound material belongs in `calendar/`.
- Facts belong in `team/`, `projects/`, `workstreams/`, `decisions/`, `risks/`, or `handoffs/`.
- `views/` summarizes existing facts; it should not create new facts.
- Local absolute paths stay in `codex/local-index.local.md`.
- Raw evidence paths stay in `codex/evidence.local.md`.
- Local runtime details stay in `codex/runtime.local.md`.
- Private upstream sync details stay in `codex/source-sync.local.md`.
- Tag scan cache stays in `codex/tag-scan-cache.local.md` or `.json`.
- Task state belongs in `tasks/graph/*.md`; generated views do not create new facts.
- Report-useful execution evidence belongs in `reports/work-traces/`.
