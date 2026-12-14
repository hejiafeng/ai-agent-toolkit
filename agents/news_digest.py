"""Realtime news digest agent.

Fetches public RSS feeds with the standard library only, deduplicates
headlines, and renders a short Markdown digest. No API keys required.
"""

import urllib.request
import xml.etree.ElementTree as ET


def fetch_headlines(feed_url, limit=10, timeout=10):
    request = urllib.request.Request(feed_url, headers={"User-Agent": "ai-agent-toolkit"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        root = ET.fromstring(response.read())
    items = []
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        if title:
            items.append({"title": title, "link": link})
        if len(items) >= limit:
            break
    return items


def dedupe(items):
    seen, out = set(), []
    for item in items:
        key = item["title"].lower()
        if key not in seen:
            seen.add(key)
            out.append(item)
    return out


def render_digest(items, heading="News Digest"):
    lines = [f"# {heading}", ""]
    for item in dedupe(items):
        lines.append(f"- [{item['title']}]({item['link']})" if item["link"] else f"- {item['title']}")
    return "\n".join(lines)
