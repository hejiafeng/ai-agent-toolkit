"""Caption/subtitle formatter: split text into readable short lines."""


def format_captions(text, max_chars=18):
    words, lines, current = text.split(), [], ""
    for word in words:
        if len(current) + len(word) + 1 > max_chars and current:
            lines.append(current)
            current = word
        else:
            current = f"{current} {word}".strip()
    if current:
        lines.append(current)
    return lines
