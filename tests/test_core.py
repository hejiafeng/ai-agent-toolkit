import tempfile
import unittest
from pathlib import Path

from agent_toolkit.core import (
    add_task, load_plan, new_plan, save_plan, summarize, update_task
)


class PlanTests(unittest.TestCase):
    def test_create_add_update_and_summary(self):
        plan = new_plan("Demo")
        task = add_task(plan, "Check source material")
        self.assertEqual(task["id"], 1)
        update_task(plan, 1, "done")
        result = summarize(plan)
        self.assertEqual(result["done"], 1)
        self.assertEqual(result["completion_percent"], 100)

    def test_round_trip_json(self):
        plan = new_plan("Round trip")
        add_task(plan, "Write tests")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "plan.json"
            save_plan(plan, path)
            loaded = load_plan(path)
            self.assertEqual(loaded["title"], "Round trip")
            self.assertEqual(len(loaded["tasks"]), 1)

    def test_reject_invalid_status(self):
        plan = new_plan("Validation")
        add_task(plan, "Task")
        with self.assertRaises(ValueError):
            update_task(plan, 1, "pretend-complete")


if __name__ == "__main__":
    unittest.main()
