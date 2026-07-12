# Collaboration Contracts

Updated: 2026-07-12
Status: template

## Working Rules

- Freeze the smallest useful loop before expanding scope.
- Every major claim should have evidence: a file, command, screenshot, log, decision, review, or manual confirmation.
- Define interfaces early enough that owners can work in parallel.
- If blocked for a meaningful period, write down the blocker, what was tried, and who can decide.
- Prefer one reviewable output per work session over vague progress.

## Workspace Buckets

- `inbox/`: unprocessed inputs, links, ideas, and requests.
- `tasks/`: actionable task pool across projects and areas.
- `projects/`: bounded projects with goals and end conditions.
- `areas/`: long-running responsibilities without a fixed end date.
- `calendar/`: deadlines, schedules, reviews, and time views.
- `decisions/`: durable decisions and tradeoffs.
- `references/`: reusable materials, sources, notes, and evidence pointers.
- `codex/`: execution maps, automation notes, local templates, and Codex operating context.

## Write Rules

- `team/`: public team facts and collaboration rules.
- `members/<member-id>/`: that member's workspace.
- `members/_template/`: reusable member template, not an identity.
- `roles/<role-id>/`: unowned role workspace.
- `views/`: reader-facing summaries.
- `workstreams/`: cross-cutting execution records or legacy single-project workstreams.
- `handoffs/`: requests, blockers, reminders, and cross-owner transfers.
- `risks/`: one risk per file.
- `projects/<project-id>/`: project-specific facts, tasks, workstreams, risks, and decisions when a project needs its own local control surface.

## Personal-Compatible Mode

If exactly one human member is registered, the console may be used like a personal affairs platform:

- The single human member is the default current operator.
- `codex/current-operator.local.md` is optional.
- `inbox/`, `tasks/`, `projects/`, `areas/`, `calendar/`, `decisions/`, `references/`, and `codex/project-map.md` become the primary operating surface.

When multiple humans are registered, use explicit owners, handoffs, and `codex/current-operator.local.md` where needed.

## Identity Registration

- Registration is limited to 3 questions:
  - `member-id`
  - public display name or role label
  - main responsibility or default role
- Do not ask a separate preferred-address question during registration.
- Optional local preferences can be added later to `members/<member-id>/registration.local.md`.
- Open responsibilities belong in `team/open-roles.md`, not `team/roster.md`.

## Path Registration

- Public `INDEX.md` records repository-relative paths only.
- Local absolute paths, private upstream paths, raw asset paths, and machine-specific material go in `codex/local-index.local.md`.
- If the local index does not exist, create it from `codex/local-index.local.template.md`.
- Public files may refer to local resources by alias or sanitized description, not by actual path.

## Execution Map

- `codex/project-map.md` maps affairs and projects to real execution environments.
- Use it for local paths, remotes, common commands, validation commands, status, and privacy notes.
- It can contain public remote URLs and repository-relative paths.
- Local-only paths or private source locations still belong in `codex/local-index.local.md`.

## Repository Ownership

- Repository owner, visibility, default branch, and permissions are project decisions.
- Before creating a repository, check `codex/repository-registry.md`.
- After creating a repository, record public metadata in `codex/repository-registry.md`.
- Write local checkout paths only in `codex/local-index.local.md` unless the path is intentionally public inside `codex/project-map.md`.
- Do not copy private repository content into this console; promote only sanitized summaries, evidence manifests, tasks, or decisions.

## Dual-Layer Registries

- Evidence public layer: `evidence/manifest.md`; local layer: `codex/evidence.local.md`.
- Runtime public layer: `codex/runtime-requirements.md`; local layer: `codex/runtime.local.md`.
- Source sync public layer: `codex/source-sync.md`; local layer: `codex/source-sync.local.md`.
- Tag scan public layer: `codex/tag-contract.md`; local layer: `codex/tag-scan-cache.local.md` or `.json`.
- Local layers are created from `.local.template.md` files, used for execution, and ignored by Git.
- Before promoting anything from local to public, remove private paths, personal details, raw logs, secrets, and unconfirmed claims.

## Definition Of Done

A task is done when at least one of these is true:

- There is a working artifact and a reproduction path.
- There is a human-confirmed decision record.
- There is shareable evidence.
- There is a template or interface sufficient for the next owner.

For machine-readable task cards, also follow `codex/workflows/task-state-contract.md`: `done` requires human evidence or high-confidence Codex evidence, and human-gated tasks cannot be closed from derived evidence alone.

## Workload And Trace Rules

- `owner` answers who is responsible; `workload_class` answers what currently limits progress.
- Only confirmed workload classifications enter formal action queues.
- Cross-session or reportable work should link a task card in `tasks/graph/` with a trace in `reports/work-traces/`.
- Long-running AI work follows `codex/workflows/long-running-ai-writeback-contract.md`.

## Escalation

- Unclear task: create or update `handoffs/<target>/`.
- Unclear dependency: update the relevant `projects/`, `tasks/`, or `workstreams/` record.
- Risk too high: update `risks/`.
- Route disagreement: add or update a `decisions/` record.
