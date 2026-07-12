# Workload Scheduling Contract

Status: template
Updated: 2026-07-12

## Purpose

This contract separates task state from the resource that currently limits progress. It supports personal and team use without treating an owner field as a scheduling model.

## Workload Classes

- `human-intensive`: attention, physical action, judgment, signing, or manual confirmation is the bottleneck.
- `ai-intensive`: Codex, scripts, search, or batch processing can make the next meaningful advance before review.
- `mixed`: the stages are understood but require a human/AI handoff; add `next_workload_class` or split the task.
- `co-design`: method, scope, or acceptance criteria must be agreed before execution.
- `external-wait`: an outside person, system, date, or condition is the bottleneck.

Confirmed classification uses:

```yaml
workload_class: ai-intensive
classification_status: confirmed
```

A mixed task should also define its next stage:

```yaml
workload_class: mixed
next_workload_class: human-intensive
split_policy: suggest
classification_status: confirmed
```

## Classification Rules

- Machine inference is a review suggestion, not an authoritative write-back.
- Only `classification_status: confirmed` enters formal workload views.
- `mixed` without `next_workload_class` enters `Needs Phase Split`.
- `co-design` enters `Co-design Needed`, not the AI execution queue.
- `external-wait` stays outside current action queues and should record a resume condition.

## Default Views

The bundled scanner uses conservative defaults:

- `Human Focus Now`: 1 primary task.
- `AI Batch Now`: 3 normal top-level tasks, up to 5 low-risk burst candidates.
- `Co-design Needed`: tasks needing a short design gate.
- `Needs Phase Split`: mixed tasks without a next stage.
- `Needs Classification`: ready tasks without confirmed classification.
- `External Wait`: blocked, waiting, or externally gated work.

Teams may change slot limits in `codex/workflows/scripts/task_graph_scan.py`. Subagents count under their parent top-level AI task.

## Co-design Exit

When co-design finishes:

- convert a small effort into `mixed` with a defined next stage; or
- split a large, risky, or critical-path effort into separate task cards.

Freeze at least the method, input boundary, acceptance criteria, and next workload class before execution.
