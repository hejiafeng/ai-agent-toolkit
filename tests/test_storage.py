import tempfile
import unittest
from pathlib import Path

from agent_toolkit.storage import load_plan, save_plan


class StorageTest(unittest.TestCase):
    def test_round_trip(self):
        plan = {"title": "Demo", "tasks": []}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "plan.json"
            save_plan(path, plan)
            self.assertEqual(load_plan(path), plan)


if __name__ == "__main__":
    unittest.main()
