# Task State Contract

Status: template
Updated: 2026-07-12

## Purpose

This contract defines machine-readable task states, dependencies, evidence, and safe automation boundaries for `tasks/graph/*.md`.

Core rule: human confirmation, Codex verification, and rule-derived conclusions must remain distinguishable.

## Task File Contract

Task files use Markdown with YAML frontmatter:

```yaml
---
id: example.release.publish
title: Publish the first release
status: ready
project: example
created_at: 2026-07-12
due: 2026-07-20
estimate_minutes: 60
depends_on:
  - example.release.validate
workload_class: ai-intensive
classification_status: confirmed
tags:
  - codex-verifiable
source_refs:
  - projects/example/INDEX.md
evidence: []
---
```

Required fields:

- `id`: stable unique ID, preferably `<project>.<domain>.<action>`.
- `title`: human-readable action title.
- `status`: current state.
- `project`: project or area identifier.

Recommended fields:

- `created_at`, `due`, `scheduled`, and `completed_at`: ISO dates.
- `estimate_minutes`: active effort estimate used for path calculations.
- `depends_on`: task IDs that must finish first.
- `owner`: optional member or role ID for team routing.
- `workload_class`, `next_workload_class`, `split_policy`, and `classification_status`: see `workload-scheduling-contract.md`.
- `tags`: filters and automation hints.
- `source_refs`: maintained source-of-truth files.
- `evidence`: completion or state evidence.

## Status Values

- `pending`: not started and not yet known to be immediately executable.
- `ready`: dependencies are satisfied and execution may start.
- `doing`: actively being executed.
- `waiting`: waiting for a person, system, date, or external condition.
- `blocked`: a named blocker prevents progress.
- `done`: completed with sufficient evidence.
- `cancelled`: intentionally stopped.
- `archived`: closed and retained only for history.

Normal transitions:

```text
pending -> ready -> doing -> done
pending|ready|doing -> waiting|blocked
waiting|blocked -> ready
pending|ready|waiting|blocked -> cancelled
done|cancelled -> archived
```

## Evidence Types

- `human`: explicit confirmation from an authorized person.
- `codex`: a reproducible file, command, log, screenshot, or source check.
- `derived`: a rule-based conclusion such as all dependencies being complete.

Tasks tagged `human-signed-required` cannot be closed from only `codex` or `derived` evidence. A `done` task should contain human evidence or high-confidence Codex evidence.

## Automation Boundary

The scanner may validate IDs and dependencies, detect cycles, compute readiness and critical paths, rank date pressure, and generate read-only views.

The scanner must not delete tasks, invent real-world completion, overwrite human evidence, auto-close human-gated work, or silently rewrite source task cards.

## Task And Trace Link

- `tasks/graph/*.md` stores current state and minimum evidence.
- `reports/work-traces/` stores the execution narrative, interpretation, risks, and next plan.
- Material decisions belong in `decisions/`, not only in a task or trace.

Use `tasks/task.template.md` to create new task cards.
