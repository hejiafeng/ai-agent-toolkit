"""Render a plain-text progress summary from a plan dict."""


def summarize(plan):
    tasks = plan.get("tasks", [])
    counts = {}
    for task in tasks:
        counts[task.get("status", "todo")] = counts.get(task.get("status", "todo"), 0) + 1
    lines = [f"Plan: {plan.get('title', 'Untitled')}", f"Tasks: {len(tasks)}"]
    for status in ("todo", "doing", "done", "blocked"):
        if counts.get(status):
            lines.append(f"- {status}: {counts[status]}")
    return "\n".join(lines)
