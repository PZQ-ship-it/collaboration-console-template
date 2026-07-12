# Reports

Status: template
Updated: 2026-07-12

## Role

This directory stores report-ready evidence and lightweight execution traces.

`reports/work-traces/` is not the final outward-facing report. Generate status updates from traces together with project indexes, task cards, evidence, and decision records.

## Structure

- `templates/`: reusable trace and status-update templates.
- `work-traces/`: execution traces grouped by project.

## Workflow

```text
tasks/graph + projects + evidence + decisions
  -> reports/work-traces
  -> weekly/advisor/stakeholder report
```

## Rules

- Do not store credentials or private raw material.
- Link to large artifacts at their maintained location instead of copying them.
- Separate facts, inference, uncertainty, and next actions.
- Check audience and privacy boundaries before producing an outward-facing report.
