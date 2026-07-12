# Long-Running AI Writeback Contract

Status: template
Updated: 2026-07-12

## Purpose

Long-running AI work must leave durable, reviewable progress without claiming that AI runtime is human effort.

## Cadence

- For non-trivial `ai-intensive`, `mixed`, or `co-design` work expected to exceed 60 minutes, confirm or create a task record before execution.
- Write back progress at least every 60 minutes.
- Use a 30-minute maximum interval for high-risk, coordination-heavy, or rapidly changing work, or when explicitly requested.

## Writeback Content

Record the elapsed window, state, produced paths, verification evidence, next step, blockers or risks, and any decision needed from a person.

Prefer project indexes, `tasks/graph/*.md`, and `reports/work-traces/` as maintained surfaces.

## Time Boundary

- Planned time blocks are not actual time spent.
- AI runtime is not human effort.
- Never write a person's `time_spent_minutes` without explicit confirmation from that person.
- Use `ai_elapsed_minutes`, an elapsed-window note, or trace evidence when the schema supports it.
- Do not expand a task schema only to record runtime; use a work trace when no suitable field exists.
