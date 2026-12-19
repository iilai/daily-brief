from datetime import datetime
from pathlib import Path

from daily_brief.rank import Ranking
from daily_brief.sources import Item

PROJECT_DIR = Path(__file__).resolve().parents[2]
BRIEFS_DIR = PROJECT_DIR / "briefs"


def write_brief(items: list[Item], ranking: Ranking, now: datetime) -> Path:
    BRIEFS_DIR.mkdir(exist_ok=True)
    path = BRIEFS_DIR / f"{now:%Y-%m-%d}.md"

    lines = [f"# Daily brief: {now:%A %d %B %Y}", "", ranking.overview, "", "## Top items", ""]

    number = 1
    for pick in ranking.picks:
        if not 0 <= pick.index < len(items):
            continue
        item = items[pick.index]
        lines.append(f"{number}. **[{item.title}]({item.link})** ({item.source})")
        lines.append(f"   {pick.why}")
        lines.append("")
        number += 1

    lines += ["## Ideas", ""]
    lines += [f"- {idea}" for idea in ranking.video_ideas]
    lines += ["", f"_{len(items)} items scanned, generated {now:%H:%M}._", ""]

    path.write_text("\n".join(lines), encoding="utf-8")
    return path