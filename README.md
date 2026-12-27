# daily-brief

A small Python program that reads tech news every morning and writes a short summary of what matters to me. The news is picked and summarised by a language model running on my own PC, so no paid AI service is needed.

## What it does

1. **Collects** the last 24 hours of news from 7 RSS/Atom feeds: releases of llama.cpp, llama-swap, Open WebUI and Ollama, the Hugging Face blog, arXiv cs.CL and Hacker News posts with 100+ points.
2. **Picks** up to 8 items with a local model (Gemma 4 12B by default) and explains in a sentence or two why each one matters.
3. **Writes** the result as a Markdown file, `briefs/YYYY-MM-DD.md`, with links to the original pages.

Windows Task Scheduler runs it every day at 6:00.

## Example

Part of the brief from 27 December 2026, exactly as the program wrote it:

> **[Frontier AI arrives in laptop-sized open models approximately 11 months later](https://epoch.ai/data-insights/laptop-open-models-eci-gap)** (Hacker News (100+ points))
> Crucial for a local LLM enthusiast, this discusses how frontier-level performance is reaching laptop-sized open models, directly impacting local hardware capabilities.
>
> _18 items scanned, generated 11:53._

## How it works

| File | Job |
|---|---|
| `sources.py` | Reads the feeds and keeps items from the last 24 hours, at most 15 per feed |
| `rank.py` | Asks the model to choose items and return them in a fixed structure |
| `write.py` | Turns the answer into a Markdown file |
| `__init__.py` | Connects the parts, sets up the model and the log file |
| `scripts/register-task.ps1` | Creates the scheduled task |

Some choices behind it:

- **The model never writes links.** It only returns the number of an item, and the program adds the real title and link from the feed. That way the links can't be made up.
- **The answer has a fixed shape.** Pydantic checks that the model returns the right fields before anything is saved.
- **One broken feed doesn't stop the run.** It is written to the log and the rest continue.
- **The API key is not in the code.** It is read from an environment variable.

## Built with

Python 3.12, uv, Pydantic AI, feedparser, llama.cpp and llama-swap.

## Running it

You need [uv](https://docs.astral.sh/uv/) and an OpenAI-compatible model server at `http://127.0.0.1:8080/v1`. I use llama-swap with a model called `gemma-4-12b`. The address and the model name are set in `build_model()` in `src/daily_brief/__init__.py`.

Set the environment variable `LLAMA_SWAP_API_KEY` to your server's key, then run:

```
uv run daily-brief
```

The scheduled task script uses the folder `C:\ai\agents\daily-brief`, so change the path if yours is different.

## Limits

- The model can explain things wrong. In the same brief it called Qwen3 an "upcoming" model, although it was already out. I check the links before I trust a summary.
- It only reads the title and the start of each summary, not the whole article.
- There are no automated tests yet.

## About the project

This is a personal project from December 2026 and part of my local AI setup at home. I built it with AI help: Claude wrote much of the code, and I set it up, ran it and tested it on my own PC.
