import calendar
import logging
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

import feedparser

FEEDS = {
    "llama.cpp releases": "https://github.com/ggml-org/llama.cpp/releases.atom",
    "llama-swap releases": "https://github.com/mostlygeek/llama-swap/releases.atom",
    "Open WebUI releases": "https://github.com/open-webui/open-webui/releases.atom",
    "Ollama releases": "https://github.com/ollama/ollama/releases.atom",
    "Hugging Face blog": "https://huggingface.co/blog/feed.xml",
    "arXiv cs.CL": "https://rss.arxiv.org/rss/cs.CL",
    "Hacker News (100+ points)": "https://hnrss.org/frontpage?points=100",
}

MAX_PER_FEED = 15


@dataclass
class Item:
    source: str
    title: str
    link: str
    published: datetime
    summary: str


def fetch_recent(hours: int = 24) -> list[Item]:
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)
    items: list[Item] = []

    for source, url in FEEDS.items():
        feed = feedparser.parse(url)
        if feed.get("bozo") and not feed.entries:
            logging.warning("%s: FAILED (%s)", source, feed.get("bozo_exception"))  # <- changed
            continue

        count = 0
        for entry in feed.entries:
            parsed = entry.get("published_parsed") or entry.get("updated_parsed")
            if parsed is None:
                continue
            published = datetime.fromtimestamp(calendar.timegm(parsed), tz=timezone.utc)
            if published < cutoff:
                continue
            items.append(
                Item(
                    source=source,
                    title=entry.get("title", "").strip(),
                    link=entry.get("link", ""),
                    published=published,
                    summary=entry.get("summary", "")[:500],
                )
            )
            count += 1
            if count >= MAX_PER_FEED:
                break

        logging.info("%s: %d new", source, count)  # <- changed

    return items