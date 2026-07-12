# Tasks

Updated: 2026-07-12
Status: template

## Purpose

Use this folder for actionable work across projects and areas.

Tasks should be small enough that an operator or owner can decide what to do next. Use machine-readable task cards when dependencies, scheduling, evidence, or cross-session tracking matter.

## Suggested Layout

```text
tasks/
  README.md
  task.template.md
  graph/        # machine-readable task cards only
  graph-view.md # generated, read-only summary
  workload-classification-review.md # optional generated review
```

## Machine-Readable Tasks

Copy `tasks/task.template.md` into `tasks/graph/<task-id>.md`, then follow:

- `codex/workflows/task-state-contract.md`
- `codex/workflows/workload-scheduling-contract.md`

Generate views with:

```powershell
python codex/workflows/scripts/task_graph_scan.py `
  --output tasks/graph-view.md `
  --classification-review-output tasks/workload-classification-review.md
```

`tasks/graph/` must contain task cards only; keep README and template files one level above so the scanner does not parse them as tasks.

Use `owner` for team routing when needed. Use `workload_class` to describe whether the next bottleneck is human attention, AI execution, co-design, or an external wait.
