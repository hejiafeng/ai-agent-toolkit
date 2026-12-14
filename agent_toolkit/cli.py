"""Command-line interface for AI Agent Toolkit."""

import argparse
import json
from pathlib import Path

from .core import add_task, load_plan, new_plan, save_plan, summarize, update_task


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="agent-toolkit")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init", help="Create a new plan")
    init.add_argument("file")
    init.add_argument("--title", required=True)

    add = sub.add_parser("add", help="Add a task")
    add.add_argument("file")
    add.add_argument("--task", required=True)

    update = sub.add_parser("update", help="Update a task status")
    update.add_argument("file")
    update.add_argument("--id", type=int, required=True)
    update.add_argument("--status", required=True)

    listing = sub.add_parser("list", help="List tasks")
    listing.add_argument("file")

    summary = sub.add_parser("summary", help="Show plan summary")
    summary.add_argument("file")

    return parser


def main() -> None:
    args = build_parser().parse_args()
    path = Path(args.file)

    if args.command == "init":
        if path.exists():
            raise SystemExit(f"Refusing to overwrite existing file: {path}")
        plan = new_plan(args.title)
        save_plan(plan, path)
        print(f"Created plan: {path}")
        return

    plan = load_plan(path)

    if args.command == "add":
        task = add_task(plan, args.task)
        save_plan(plan, path)
        print(f"Added task #{task['id']}: {task['description']}")
    elif args.command == "update":
        task = update_task(plan, args.id, args.status)
        save_plan(plan, path)
        print(f"Updated task #{task['id']} to {task['status']}")
    elif args.command == "list":
        if not plan["tasks"]:
            print("No tasks yet.")
        for task in plan["tasks"]:
            print(f"[{task['status']:<7}] #{task['id']}: {task['description']}")
    elif args.command == "summary":
        print(json.dumps({"title": plan["title"], **summarize(plan)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
