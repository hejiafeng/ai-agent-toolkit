import unittest

from agents.analytics_review import review_post
from agents.caption_formatter import format_captions
from agents.script_builder import build_script
from agents.topic_scorer import rank_topics, score_topic


class ContentAgentsTest(unittest.TestCase):
    def test_topic_ranking(self):
        topics = [{"demand": 9, "fit": 9, "freshness": 8, "competition": 2},
                  {"demand": 2, "fit": 2, "freshness": 1, "competition": 9}]
        self.assertGreater(score_topic(topics[0]), score_topic(topics[1]))
        self.assertIs(rank_topics(topics)[0], topics[0])

    def test_script_and_captions(self):
        script = build_script("Demo", "Stop scrolling", ["Point one"], "Follow for more")
        self.assertIn("Hook", script)
        self.assertTrue(all(len(l) <= 30 for l in format_captions("one two three four five six")))

    def test_review(self):
        self.assertIn("scale", review_post({"views": 1000, "completion_rate": 0.6})["verdict"])


if __name__ == "__main__":
    unittest.main()
