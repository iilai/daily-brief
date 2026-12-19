import logging
import os
from datetime import datetime

os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")
os.environ.setdefault("PYDANTIC_AI_NO_VERSION_CHECK", "1")

from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai_compatible import OpenAICompatibleProvider

from daily_brief.rank import rank
from daily_brief.sources import fetch_recent
from daily_brief.write import PROJECT_DIR, write_brief

LOG_DIR = PROJECT_DIR / "logs"


def build_model(name: str = "qwen4-35b-a3b") -> OpenAIChatModel:
    provider = OpenAICompatibleProvider(
        "llama-swap",
        base_url="http://127.0.0.1:8080/v1",
        api_key=os.environ["LLAMA_SWAP_API_KEY"],
    )
    return OpenAIChatModel(name, provider=provider)


def setup_logging() -> None:
    LOG_DIR.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[
            logging.FileHandler(LOG_DIR / "daily-brief.log", encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )


def main() -> None:
    setup_logging()
    logging.info("Run started")
    try:
        items = fetch_recent(hours=24)
        if not items:
            logging.warning("No new items, nothing to write")
            return
        ranking = rank(items, build_model())
        path = write_brief(items, ranking, datetime.now())
        logging.info("Wrote %s (%d items scanned, %d picks)", path, len(items), len(ranking.picks))
    except Exception:
        logging.exception("Run failed")
        raise