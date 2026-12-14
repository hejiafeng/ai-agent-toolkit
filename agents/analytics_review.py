"""Post-publish review: turn metrics into keep/fix/drop decisions."""


def review_post(metrics):
    views = metrics.get("views", 0)
    completion = metrics.get("completion_rate", 0)  # 0-1
    saves = metrics.get("saves", 0)
    verdict = "drop"
    if completion >= 0.5 and views > 0:
        verdict = "scale: make a follow-up"
    elif completion >= 0.35:
        verdict = "fix hook and retest"
    elif saves > views * 0.02 and views > 0:
        verdict = "keep: high save rate, weak reach"
    return {"verdict": verdict, "completion_rate": completion, "views": views}
