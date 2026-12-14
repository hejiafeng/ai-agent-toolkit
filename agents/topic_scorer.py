"""Topic scoring for short-form content.

Scores candidate topics on demand signals you supply (search interest,
competition, fit with your niche) so选题 decisions are explicit, not vibes.
"""


def score_topic(topic):
    demand = topic.get("demand", 0)          # 0-10 search/audience interest
    competition = topic.get("competition", 0)  # 0-10, higher is worse
    fit = topic.get("fit", 0)                # 0-10 niche fit
    freshness = topic.get("freshness", 0)    # 0-10 trend timing
    score = demand * 3 + fit * 3 + freshness * 2 - competition * 2
    return max(0, min(100, round(score * 100 / 60)))


def rank_topics(topics):
    return sorted(topics, key=score_topic, reverse=True)
