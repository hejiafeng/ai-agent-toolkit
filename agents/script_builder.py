"""Short-video script builder (hook -> value -> payoff -> CTA)."""


def build_script(topic, hook, points, cta, seconds=40):
    lines = [f"# {topic} (~{seconds}s)", "", f"[0-3s Hook] {hook}"]
    step = max(3, (seconds - 8) // max(1, len(points)))
    t = 3
    for point in points:
        lines.append(f"[{t}-{t + step}s] {point}")
        t += step
    lines.append(f"[{t}-{seconds}s CTA] {cta}")
    return "\n".join(lines)
