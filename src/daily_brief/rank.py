import re

from pydantic import BaseModel, Field
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel

from daily_brief.sources import Item

INSTRUCTIONS = """You write a daily news brief for one reader.

The reader runs a local AI setup at home: llama.cpp, llama-swap, Open WebUI
and Ollama on Windows with an RTX 5080 (16 GB VRAM). He is an ICT student
interested in local LLMs, RAG, AI agents, Python and new open models.

You get a numbered list of today's news items. Pick the items that matter
most to this reader, best first. Updates to the tools he runs matter.
Pick at most one release per tool (the newest notable one).
llama.cpp publishes many small builds: only pick one if it is notable.
Ignore release candidates (versions ending in -rc) unless nothing else exists.

Use only the item numbers from the list. Do not invent items or links."""


class Pick(BaseModel):
    index: int = Field(description="Number of the item in the list")
    why: str = Field(description="One or two sentences: why this matters to the reader")


class Ranking(BaseModel):
    overview: str = Field(description="Two or three sentences summarising today's news")
    picks: list[Pick] = Field(description="The most relevant items, best first, at most 8")
    video_ideas: list[str] = Field(
        description="Three short video or blog post ideas based on today's items"
    )


def _clean(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def format_items(items: list[Item]) -> str:
    lines = []
    for i, item in enumerate(items):
        lines.append(f"[{i}] ({item.source}) {item.title}\n{_clean(item.summary)}")
    return "\n\n".join(lines)


def rank(items: list[Item], model: OpenAIChatModel) -> Ranking:
    agent = Agent(model, output_type=Ranking, instructions=INSTRUCTIONS)
    result = agent.run_sync(format_items(items))
    return result.output