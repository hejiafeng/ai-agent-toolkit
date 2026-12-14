"""Local JSON storage helpers."""

import json
from pathlib import Path


def load_plan(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def save_plan(path, plan):
    Path(path).write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
