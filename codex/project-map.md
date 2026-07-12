# Project Map

Updated: 2026-07-12
Status: template

This file maps affairs, projects, areas, workflows, and references to execution environments Codex or team members can actually use.

It is the bridge from the operating console to real repositories, folders, commands, and validation paths.

## How To Use

Each entry should include as many of these fields as useful:

- `Affair / Project`: human-readable name.
- `Type`: project / area / task / reference / workflow.
- `Local Path`: repository-relative path or intentionally shareable path.
- `Remote Repository`: public or team-shareable remote URL.
- `Common Commands`: start, test, build, validate, or inspect commands.
- `Related Skills`: optional Codex skills or workflows.
- `Status`: active / paused / archived / unknown.
- `Notes`: privacy boundary, source boundary, validation caveats.
- `Related Tasks`: task cards under `tasks/graph/`.
- `Work Traces`: report-ready traces under `reports/work-traces/`.

Local-only paths, private source locations, and machine-specific details belong in `codex/local-index.local.md`.

## Entries

### console

- `Affair / Project`: Collaboration console itself
- `Type`: workflow
- `Local Path`: `.`
- `Remote Repository`: `<remote URL after activation>`
- `Common Commands`: `git status --short --branch`; `rg -n "<project-specific leakage regex>" .`
- `Related Skills`: `codex-consensus-plan`, `human-ai-async-work-planner`
- `Status`: template
- `Notes`: Replace this entry after activation. In single-person mode, this map can be used like a personal execution map.
- `Related Tasks`: `tasks/graph/<task-id>.md`
- `Work Traces`: `reports/work-traces/<project-id>/`
