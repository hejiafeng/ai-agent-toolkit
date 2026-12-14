import unittest

from agent_toolkit.report import summarize


class SummarizeTest(unittest.TestCase):
    def test_counts_statuses(self):
        plan = {"title": "Demo", "tasks": [{"status": "done"}, {"status": "todo"}]}
        text = summarize(plan)
        self.assertIn("Demo", text)
        self.assertIn("done: 1", text)


if __name__ == "__main__":
    unittest.main()
