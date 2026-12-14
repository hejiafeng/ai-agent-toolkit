import unittest

from agents.news_digest import dedupe, render_digest
from agents.video_edit_planner import plan_cuts, render_edl


class AgentsTest(unittest.TestCase):
    def test_dedupe_and_digest(self):
        items = [{"title": "A", "link": "x"}, {"title": "a", "link": "y"}]
        self.assertEqual(len(dedupe(items)), 1)
        self.assertIn("# News Digest", render_digest(items))

    def test_plan_cuts_merges_close_segments(self):
        segments = [
            {"start": 0, "end": 2, "text": "hook"},
            {"start": 3, "end": 5, "text": "payoff"},
            {"start": 20, "end": 22, "text": "later"},
        ]
        cuts = plan_cuts(segments)
        self.assertEqual(len(cuts), 2)
        self.assertIn("001", render_edl(cuts))


if __name__ == "__main__":
    unittest.main()
