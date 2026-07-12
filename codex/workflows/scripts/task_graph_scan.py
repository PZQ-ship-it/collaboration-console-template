#!/usr/bin/env python3
"""Scan repo-local Markdown task graph files.

The scanner intentionally has no third-party dependencies. It supports the
small YAML subset used by tasks/graph/*.md and emits a Markdown report.
"""

from __future__ import annotations

import argparse
import math
from collections import defaultdict, deque
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from typing import Any


DONE_STATUSES = {"done", "cancelled", "archived"}
ACTIVE_STATUSES = {"pending", "ready", "doing", "waiting", "blocked"}
ALL_STATUSES = DONE_STATUSES | ACTIVE_STATUSES
WORKLOAD_CLASSES = {
    "human-intensive",
    "ai-intensive",
    "mixed",
    "co-design",
    "external-wait",
}
NEXT_WORKLOAD_CLASSES = {
    "human-intensive",
    "ai-intensive",
    "co-design",
    "external-wait",
}
CLASSIFICATION_STATUSES = {"inferred", "confirmed"}
SPLIT_POLICIES = {"none", "suggest", "required"}
DEFAULT_HUMAN_SLOTS = 1
DEFAULT_AI_SLOTS_NORMAL = 3
DEFAULT_AI_SLOTS_BURST = 5


@dataclass
class Task:
    id: str
    title: str
    status: str
    project: str
    path: Path
    estimate_minutes: int = 0
    depends_on: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    due: date | None = None
    scheduled: date | None = None
    workload_class: str | None = None
    next_workload_class: str | None = None
    split_policy: str | None = None
    classification_status: str | None = None


@dataclass
class WorkloadInference:
    workload_class: str
    confidence: str
    reason: str
    suggested_next: str
    needs_user_review: bool = True


def parse_date(value: Any) -> date | None:
    if not value:
        return None
    if isinstance(value, date):
        return value
    text = str(value).strip().strip('"').strip("'")
    if not text:
        return None
    return datetime.strptime(text, "%Y-%m-%d").date()


def parse_scalar(text: str) -> Any:
    text = text.strip()
    if text in {"[]", ""}:
        return []
    if text.startswith("[") and text.endswith("]"):
        body = text[1:-1].strip()
        if not body:
            return []
        return [part.strip().strip('"').strip("'") for part in body.split(",")]
    if text.isdigit():
        return int(text)
    return text.strip('"').strip("'")


def parse_optional_text(value: Any) -> str | None:
    if value is None or value == "":
        return None
    if isinstance(value, list):
        return None
    text = str(value).strip().strip('"').strip("'")
    return text or None


def parse_frontmatter(path: Path) -> dict[str, Any]:
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{path}: missing YAML frontmatter")

    frontmatter: list[str] = []
    for line in lines[1:]:
        if line.strip() == "---":
            break
        frontmatter.append(line)
    else:
        raise ValueError(f"{path}: unterminated YAML frontmatter")

    data: dict[str, Any] = {}
    current_key: str | None = None
    for raw in frontmatter:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith("  - ") and current_key:
            data.setdefault(current_key, []).append(parse_scalar(raw[4:]))
            continue
        if raw.startswith("  ") and current_key:
            # Nested evidence maps are kept as raw text in v1; the scanner does
            # not need them for graph operations.
            continue
        if ":" not in raw:
            continue
        key, value = raw.split(":", 1)
        key = key.strip()
        value = value.strip()
        current_key = key
        if value == "":
            data[key] = []
        else:
            data[key] = parse_scalar(value)
    return data


def load_tasks(root: Path) -> list[Task]:
    tasks: list[Task] = []
    for path in sorted(root.glob("*.md")):
        data = parse_frontmatter(path)
        missing = [key for key in ("id", "title", "status", "project") if key not in data]
        if missing:
            raise ValueError(f"{path}: missing required fields {missing}")
        depends_on = data.get("depends_on", [])
        tags = data.get("tags", [])
        if not isinstance(depends_on, list):
            raise ValueError(f"{path}: depends_on must be a list")
        if not isinstance(tags, list):
            raise ValueError(f"{path}: tags must be a list")
        status = str(data["status"])
        if status not in ALL_STATUSES:
            raise ValueError(f"{path}: unsupported status {status!r}")
        estimate_minutes = int(data.get("estimate_minutes", 0) or 0)
        if estimate_minutes < 0:
            raise ValueError(f"{path}: estimate_minutes must be non-negative")
        workload_class = parse_optional_text(data.get("workload_class"))
        next_workload_class = parse_optional_text(data.get("next_workload_class"))
        split_policy = parse_optional_text(data.get("split_policy"))
        classification_status = parse_optional_text(data.get("classification_status"))
        if workload_class and workload_class not in WORKLOAD_CLASSES:
            raise ValueError(f"{path}: unsupported workload_class {workload_class!r}")
        if next_workload_class and next_workload_class not in NEXT_WORKLOAD_CLASSES:
            raise ValueError(
                f"{path}: unsupported next_workload_class {next_workload_class!r}"
            )
        if split_policy and split_policy not in SPLIT_POLICIES:
            raise ValueError(f"{path}: unsupported split_policy {split_policy!r}")
        if classification_status and classification_status not in CLASSIFICATION_STATUSES:
            raise ValueError(
                f"{path}: unsupported classification_status {classification_status!r}"
            )
        tasks.append(
            Task(
                id=str(data["id"]),
                title=str(data["title"]),
                status=status,
                project=str(data["project"]),
                path=path,
                estimate_minutes=estimate_minutes,
                depends_on=[str(item) for item in depends_on],
                tags=[str(item) for item in tags],
                due=parse_date(data.get("due")),
                scheduled=parse_date(data.get("scheduled")),
                workload_class=workload_class,
                next_workload_class=next_workload_class,
                split_policy=split_policy,
                classification_status=classification_status,
            )
        )
    return tasks


def infer_workload(task: Task) -> WorkloadInference:
    tags = {tag.lower() for tag in task.tags}

    if task.status in {"waiting", "blocked"} or "waiting-external" in tags:
        return WorkloadInference(
            "external-wait",
            "high",
            "The task is waiting/blocked or tagged waiting-external.",
            "Record the resume condition or review date and keep it outside current action queues.",
            needs_user_review=False,
        )

    if "co-design" in tags or "design-gate" in tags:
        return WorkloadInference(
            "co-design",
            "high",
            "The task is explicitly tagged for a design gate.",
            "Freeze method, input boundary, acceptance criteria, and the next workload class.",
        )

    if "offline" in tags or "errand" in tags or "appointment" in tags:
        return WorkloadInference(
            "human-intensive",
            "high",
            "Offline, errand, or appointment work requires a person's action window.",
            "Confirm the classification before placing it in Human Focus Now.",
            needs_user_review=False,
        )

    if "human-review" in tags or "judgment" in tags:
        return WorkloadInference(
            "human-intensive",
            "high",
            "The task explicitly requires human review or judgment.",
            "Keep AI work assistive and preserve the human decision gate.",
        )

    if "skill" in tags or "workflow" in tags:
        return WorkloadInference(
            "ai-intensive",
            "high",
            "Skill or workflow implementation can usually be advanced by Codex before review.",
            "Confirm before adding it to AI Batch Now; count it as one top-level AI slot.",
        )

    if "codex-verifiable" in tags:
        return WorkloadInference(
            "ai-intensive",
            "high",
            "The result is explicitly marked as verifiable by files or commands.",
            "Confirm before adding it to AI Batch Now.",
            needs_user_review=False,
        )

    if "market-scan" in tags or "prioritization" in tags or "planning" in tags:
        return WorkloadInference(
            "ai-intensive",
            "medium",
            "Scanning, prioritization, and planning drafts can usually be batched before review.",
            "Confirm for AI Batch Now and add a human-review stage for consequential choices.",
        )

    if "reading" in tags:
        return WorkloadInference(
            "mixed",
            "medium",
            "Reading work often combines AI preparation with human close reading or judgment.",
            "Add next_workload_class or split the stages before scheduling.",
        )

    if "research" in tags and ("survey" in tags or "literature" in tags):
        return WorkloadInference(
            "ai-intensive",
            "medium",
            "Survey or literature collection can usually produce an AI-prepared draft.",
            "Confirm for AI Batch Now and require human review of coverage and omissions.",
        )

    if "research" in tags:
        return WorkloadInference(
            "mixed",
            "low",
            "Research often combines AI collection with human judgment, and the tags are insufficient.",
            "Add next_workload_class or split the resource and judgment stages.",
        )

    if "human-signed-required" in tags:
        return WorkloadInference(
            "human-intensive",
            "medium",
            "The task requires human confirmation or signature and cannot be auto-closed.",
            "Keep the human acceptance gate and confirm scheduling separately.",
        )

    return WorkloadInference(
        "human-intensive",
        "low",
        "No reliable workload signal is present; defaulting conservatively to human attention.",
        "Review manually and add tags or a confirmed workload_class.",
    )


def confirmed_workload(task: Task) -> str | None:
    if task.classification_status != "confirmed":
        return None
    if task.workload_class not in WORKLOAD_CLASSES:
        return None
    if task.workload_class == "mixed":
        if task.next_workload_class in NEXT_WORKLOAD_CLASSES:
            return task.next_workload_class
        return "mixed"
    return task.workload_class


def workload_label(task: Task) -> str:
    confirmed = confirmed_workload(task)
    if confirmed:
        if task.workload_class == "mixed" and task.next_workload_class:
            return f"workload: mixed -> {confirmed}"
        return f"workload: {confirmed}"
    inferred = infer_workload(task)
    return f"inferred: {inferred.workload_class}/{inferred.confidence}"


def topological_sort(tasks: list[Task]) -> tuple[list[str], list[str]]:
    ids = {task.id for task in tasks}
    indegree = {task.id: 0 for task in tasks}
    children: dict[str, list[str]] = defaultdict(list)
    missing: list[str] = []

    for task in tasks:
        for dep in task.depends_on:
            if dep not in ids:
                missing.append(f"{task.id} -> {dep}")
                continue
            children[dep].append(task.id)
            indegree[task.id] += 1

    queue = deque(sorted([task_id for task_id, degree in indegree.items() if degree == 0]))
    order: list[str] = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for child in sorted(children[node]):
            indegree[child] -= 1
            if indegree[child] == 0:
                queue.append(child)

    cycle_nodes = sorted([task_id for task_id, degree in indegree.items() if degree > 0])
    return order, missing + cycle_nodes


def compute_ready(tasks_by_id: dict[str, Task]) -> list[Task]:
    ready: list[Task] = []
    for task in tasks_by_id.values():
        if task.status in DONE_STATUSES or task.status in {"waiting", "blocked"}:
            continue
        deps_done = all(tasks_by_id[dep].status in DONE_STATUSES for dep in task.depends_on)
        if deps_done:
            ready.append(task)
    return sorted(ready, key=lambda task: (task.due or date.max, task.project, task.id))


def compute_longest_paths(tasks_by_id: dict[str, Task], order: list[str]) -> dict[str, int]:
    longest: dict[str, int] = {}
    for task_id in order:
        task = tasks_by_id[task_id]
        if task.status in DONE_STATUSES:
            longest[task_id] = 0
            continue
        dep_lengths = [longest.get(dep, 0) for dep in task.depends_on]
        longest[task_id] = (max(dep_lengths) if dep_lengths else 0) + task.estimate_minutes
    return longest


def reconstruct_critical_path(
    tasks_by_id: dict[str, Task], longest: dict[str, int], order: list[str]
) -> list[str]:
    active_ids = [task_id for task_id in order if tasks_by_id[task_id].status not in DONE_STATUSES]
    if not active_ids:
        return []
    current = max(active_ids, key=lambda task_id: longest.get(task_id, 0))
    path = [current]
    while True:
        task = tasks_by_id[current]
        active_deps = [dep for dep in task.depends_on if tasks_by_id[dep].status not in DONE_STATUSES]
        if not active_deps:
            break
        current = max(active_deps, key=lambda dep: longest.get(dep, 0))
        path.append(current)
    return list(reversed(path))


def downstream_slack_days(
    task_id: str,
    tasks_by_id: dict[str, Task],
    children: dict[str, list[str]],
    today: date,
    daily_capacity_minutes: int,
) -> int | None:
    best: int | None = None
    stack: list[tuple[str, int]] = [(task_id, 0)]
    while stack:
        current_id, before_minutes = stack.pop()
        current = tasks_by_id[current_id]
        if current.status in DONE_STATUSES:
            current_total = before_minutes
        else:
            current_total = before_minutes + current.estimate_minutes
        if current.due:
            days_available = (current.due - today).days
            workdays_needed = math.ceil(current_total / daily_capacity_minutes) if current_total else 0
            slack = days_available - workdays_needed
            best = slack if best is None else min(best, slack)
        for child_id in children[current_id]:
            if tasks_by_id[child_id].status not in DONE_STATUSES:
                stack.append((child_id, current_total))
    return best


def urgency(task: Task, today: date, blocks_count: int) -> float:
    score = 0.0
    if task.due:
        days = (task.due - today).days
        if days < 0:
            score += 40
        elif days == 0:
            score += 30
        elif days <= 2:
            score += 20
        elif days <= 7:
            score += 10
    if "deadline" in task.tags:
        score += 8
    if "appointment" in task.tags:
        score += 7
    if "human-signed-required" in task.tags:
        score += 4
    if "flexible" in task.tags:
        score -= 4
    score += blocks_count * 5
    if task.status == "doing":
        score += 3
    if task.status in {"waiting", "blocked"}:
        score -= 20
    return score


def format_minutes(minutes: int) -> str:
    if minutes < 60:
        return f"{minutes}m"
    hours = minutes / 60
    if hours.is_integer():
        return f"{int(hours)}h"
    return f"{hours:.1f}h"


def write_report(tasks: list[Task], today: date, output: Path, daily_capacity_minutes: int) -> None:
    tasks_by_id = {task.id: task for task in tasks}
    if len(tasks_by_id) != len(tasks):
        seen: set[str] = set()
        dupes: set[str] = set()
        for task in tasks:
            if task.id in seen:
                dupes.add(task.id)
            seen.add(task.id)
        raise ValueError(f"duplicate task ids: {sorted(dupes)}")

    order, graph_errors = topological_sort(tasks)
    if graph_errors:
        raise ValueError(f"graph errors: {graph_errors}")

    children: dict[str, list[str]] = defaultdict(list)
    for task in tasks:
        for dep in task.depends_on:
            children[dep].append(task.id)

    ready = compute_ready(tasks_by_id)
    longest = compute_longest_paths(tasks_by_id, order)
    critical = reconstruct_critical_path(tasks_by_id, longest, order)
    active = [task for task in tasks if task.status not in DONE_STATUSES]
    ranked_ready = sorted(
        ready,
        key=lambda task: (-urgency(task, today, len(children[task.id])), task.due or date.max, task.id),
    )
    confirmed_ready = [task for task in ranked_ready if confirmed_workload(task)]
    needs_classification = [task for task in ranked_ready if not confirmed_workload(task)]
    human_ready = [task for task in confirmed_ready if confirmed_workload(task) == "human-intensive"]
    ai_ready = [task for task in confirmed_ready if confirmed_workload(task) == "ai-intensive"]
    co_design_ready = [task for task in confirmed_ready if confirmed_workload(task) == "co-design"]
    needs_phase_split = [
        task
        for task in confirmed_ready
        if task.workload_class == "mixed" and not task.next_workload_class
    ]
    external_wait = [
        task
        for task in active
        if task.status in {"blocked", "waiting"} or confirmed_workload(task) == "external-wait"
    ]

    lines: list[str] = []
    lines.append("# Task Graph Scan Report")
    lines.append("")
    lines.append(f"Generated: {today.isoformat()}")
    lines.append(f"Task count: {len(tasks)}")
    lines.append("")
    lines.append("## Ready Now")
    lines.append("")
    if ranked_ready:
        for task in ranked_ready:
            due = task.due.isoformat() if task.due else "none"
            score = urgency(task, today, len(children[task.id]))
            lines.append(
                f"- `{task.id}` ({task.project}, due: {due}, urgency: {score:.1f}, {workload_label(task)})"
                f" - {task.title}"
            )
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## Human Focus Now")
    lines.append("")
    if human_ready:
        for task in human_ready[:DEFAULT_HUMAN_SLOTS]:
            lines.append(f"- `{task.id}` - {task.title}")
        if len(human_ready) > DEFAULT_HUMAN_SLOTS:
            lines.append(f"- Deferred by human slot limit: {len(human_ready) - DEFAULT_HUMAN_SLOTS}")
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## AI Batch Now")
    lines.append("")
    lines.append(f"Capacity: {DEFAULT_AI_SLOTS_NORMAL} normal / {DEFAULT_AI_SLOTS_BURST} burst")
    if ai_ready:
        for task in ai_ready[:DEFAULT_AI_SLOTS_NORMAL]:
            lines.append(f"- `{task.id}` - {task.title}")
        burst = ai_ready[DEFAULT_AI_SLOTS_NORMAL:DEFAULT_AI_SLOTS_BURST]
        if burst:
            lines.append("")
            lines.append("Burst candidates:")
            for task in burst:
                lines.append(f"- `{task.id}` - {task.title}")
        if len(ai_ready) > DEFAULT_AI_SLOTS_BURST:
            lines.append(f"- Deferred by AI burst limit: {len(ai_ready) - DEFAULT_AI_SLOTS_BURST}")
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## Co-design Needed")
    lines.append("")
    if co_design_ready:
        for task in co_design_ready:
            lines.append(f"- `{task.id}` - {task.title}")
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## Needs Phase Split")
    lines.append("")
    if needs_phase_split:
        for task in needs_phase_split:
            lines.append(f"- `{task.id}` - {task.title}")
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## Needs Classification")
    lines.append("")
    if needs_classification:
        for task in needs_classification:
            inferred = infer_workload(task)
            lines.append(
                f"- `{task.id}` -> inferred `{inferred.workload_class}` ({inferred.confidence})"
                f" - {inferred.reason}"
            )
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## External Wait")
    lines.append("")
    if external_wait:
        for task in sorted(external_wait, key=lambda item: item.id):
            lines.append(f"- `{task.id}` [{task.status}] - {task.title}")
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## Critical Path")
    lines.append("")
    if critical:
        total = sum(tasks_by_id[task_id].estimate_minutes for task_id in critical)
        lines.append(f"- Total active estimate: {format_minutes(total)}")
        lines.append("- " + " -> ".join(f"`{task_id}`" for task_id in critical))
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## Topological Order")
    lines.append("")
    if order:
        for task_id in order:
            task = tasks_by_id[task_id]
            lines.append(f"- `{task_id}` [{task.status}] - {task.title}")
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## Slack / Date Pressure")
    lines.append("")
    if active:
        for task in sorted(active, key=lambda item: (item.due or date.max, item.project, item.id)):
            slack = downstream_slack_days(
                task.id, tasks_by_id, children, today, daily_capacity_minutes
            )
            slack_text = "n/a" if slack is None else f"{slack} workday(s)"
            if task.due:
                days = (task.due - today).days
                lines.append(
                    f"- `{task.id}` due {task.due.isoformat()}: {days} calendar day(s) remaining; slack: {slack_text}"
                )
            else:
                lines.append(
                    f"- `{task.id}` due none: unscheduled; downstream slack: {slack_text}"
                )
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## Blocked Or Waiting")
    lines.append("")
    blocked_waiting = [task for task in active if task.status in {"blocked", "waiting"}]
    if blocked_waiting:
        for task in sorted(blocked_waiting, key=lambda item: item.id):
            lines.append(f"- `{task.id}` [{task.status}] - {task.title}")
    else:
        lines.append("- None")
    lines.append("")
    lines.append("## Validation")
    lines.append("")
    lines.append("- IDs unique: yes")
    lines.append("- Dependency references valid: yes")
    lines.append("- Cycles detected: no")
    lines.append("")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")


def escape_table_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def write_classification_review(tasks: list[Task], today: date, output: Path) -> None:
    lines: list[str] = []
    lines.append("# Workload Classification Review")
    lines.append("")
    lines.append(f"Generated: {today.isoformat()}")
    lines.append("")
    lines.append(
        "This file compares confirmed workload classifications with machine suggestions. Only "
        "`classification_status: confirmed` enters formal scheduling views."
    )
    lines.append("")
    lines.append("## Scheduler Defaults")
    lines.append("")
    lines.append(f"- Human slots: {DEFAULT_HUMAN_SLOTS}")
    lines.append(f"- AI slots: {DEFAULT_AI_SLOTS_NORMAL} normal / {DEFAULT_AI_SLOTS_BURST} burst")
    lines.append("- Subagents count as the parent top-level AI slot.")
    lines.append("")
    lines.append("## Review Table")
    lines.append("")
    lines.append(
        "| task_id | status | confirmed_class | classification_status | inferred_class | confidence | review_state | reason | suggested_next |"
    )
    lines.append("|---|---|---|---|---|---:|---|---|---|")
    for task in sorted(tasks, key=lambda item: (item.status in DONE_STATUSES, item.project, item.id)):
        inferred = infer_workload(task)
        confirmed_class = task.workload_class if task.classification_status == "confirmed" else ""
        if task.classification_status == "confirmed":
            review_state = "confirmed"
        elif inferred.needs_user_review:
            review_state = "needs review"
        else:
            review_state = "auto-suggested"
        lines.append(
            "| "
            + " | ".join(
                [
                    f"`{task.id}`",
                    escape_table_cell(task.status),
                    f"`{confirmed_class}`" if confirmed_class else "",
                    escape_table_cell(task.classification_status or ""),
                    f"`{inferred.workload_class}`",
                    escape_table_cell(inferred.confidence),
                    review_state,
                    escape_table_cell(inferred.reason),
                    escape_table_cell(inferred.suggested_next),
                ]
            )
            + " |"
        )
    lines.append("")
    lines.append("## Write-back Rule")
    lines.append("")
    lines.append(
        "Review unconfirmed tasks here first. After confirmation, write `workload_class` and "
        "`classification_status: confirmed` back to `tasks/graph/*.md`. Mixed tasks also need "
        "`next_workload_class` or an explicit stage split."
    )
    lines.append("")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks-dir", default="tasks/graph")
    parser.add_argument("--output", default="tasks/graph-view.md")
    parser.add_argument("--classification-review-output")
    parser.add_argument("--today", default=date.today().isoformat())
    parser.add_argument("--daily-capacity-minutes", type=int, default=240)
    args = parser.parse_args()

    today = parse_date(args.today)
    if today is None:
        raise SystemExit("--today must be YYYY-MM-DD")
    if args.daily_capacity_minutes <= 0:
        raise SystemExit("--daily-capacity-minutes must be positive")
    tasks = load_tasks(Path(args.tasks_dir))
    write_report(tasks, today, Path(args.output), args.daily_capacity_minutes)
    if args.classification_review_output:
        write_classification_review(tasks, today, Path(args.classification_review_output))


if __name__ == "__main__":
    main()
