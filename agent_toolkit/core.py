"""Core data model and operations for local task plans."""

from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any

VALID_STATUSES = {"todo", "doing", "done", "blocked"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def new_plan(title: str) -> dict[str, Any]:
    title = title.strip()
    if not title:
        raise ValueError("Plan title cannot be empty.")
    timestamp = _now()
    return {
        "schema_version": 1,
        "title": title,
        "created_at": timestamp,
        "updated_at": timestamp,
        "tasks": [],
        "events": [{"at": timestamp, "event": "plan_created", "detail": title}],
    }


def load_plan(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        plan = json.load(handle)
    if plan.get("schema_version") != 1 or not isinstance(plan.get("tasks"), list):
        raise ValueError("Unsupported or invalid plan file.")
    return plan


def save_plan(plan: dict[str, Any], path: str | Path) -> None:
    plan["updated_at"] = _now()
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        json.dumps(plan, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def add_task(plan: dict[str, Any], description: str) -> dict[str, Any]:
    description = description.strip()
    if not description:
        raise ValueError("Task description cannot be empty.")
    next_id = max((task["id"] for task in plan["tasks"]), default=0) + 1
    task = {
        "id": next_id,
        "description": description,
        "status": "todo",
        "created_at": _now(),
        "updated_at": _now(),
    }
    plan["tasks"].append(task)
    plan["events"].append(
        {"at": _now(), "event": "task_added", "detail": f"{next_id}: {description}"}
    )
    return task


def update_task(plan: dict[str, Any], task_id: int, status: str) -> dict[str, Any]:
    if status not in VALID_STATUSES:
        raise ValueError(f"Status must be one of: {', '.join(sorted(VALID_STATUSES))}")
    for task in plan["tasks"]:
        if task["id"] == task_id:
            previous = task["status"]
            task["status"] = status
            task["updated_at"] = _now()
            plan["events"].append({
                "at": _now(),
                "event": "task_status_changed",
                "detail": f"{task_id}: {previous} -> {status}",
            })
            return task
    raise KeyError(f"Task {task_id} was not found.")


def summarize(plan: dict[str, Any]) -> dict[str, int]:
    counts = {status: 0 for status in sorted(VALID_STATUSES)}
    for task in plan["tasks"]:
        status = task.get("status")
        if status not in counts:
            raise ValueError(f"Invalid task status in plan: {status}")
        counts[status] += 1
    total = len(plan["tasks"])
    counts["total"] = total
    counts["completion_percent"] = round(counts["done"] * 100 / total) if total else 0
    return counts
