"""Auto video-editing planner.

Turns a timestamped transcript into a cut plan: keeps segments that match
keywords, drops long silences, and emits an edit decision list (EDL) that
ffmpeg or an editor can follow. Planning only; rendering stays explicit.
"""


def plan_cuts(segments, keywords=(), max_silence=1.5):
    """segments: list of {start, end, text}. Returns kept segments."""
    kept = []
    for seg in segments:
        text = seg.get("text", "")
        if keywords and not any(k.lower() in text.lower() for k in keywords):
            continue
        if seg["end"] - seg["start"] <= 0:
            continue
        kept.append({"start": seg["start"], "end": seg["end"], "text": text})
    merged = []
    for seg in kept:
        if merged and seg["start"] - merged[-1]["end"] <= max_silence:
            merged[-1]["end"] = seg["end"]
            merged[-1]["text"] = (merged[-1]["text"] + " " + seg["text"]).strip()
        else:
            merged.append(dict(seg))
    return merged


def render_edl(cuts):
    lines = ["# Edit Decision List"]
    for i, cut in enumerate(cuts, 1):
        lines.append(f"{i:03d}  {cut['start']:.2f} -> {cut['end']:.2f}  {cut['text']}")
    return "\n".join(lines)
