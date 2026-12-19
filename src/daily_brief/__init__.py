import os
os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")
os.environ.setdefault("PYDANTIC_AI_NO_VERSION_CHECK", "1")

from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai_compatible import OpenAICompatibleProvider


def build_model(name: str = "qwen4-35b-a3b") -> OpenAIChatModel:
    provider = OpenAICompatibleProvider(
        "llama-swap",
        base_url="http://127.0.0.1:8080/v1",
        api_key=os.environ["LLAMA_SWAP_API_KEY"],
    )
    return OpenAIChatModel(name, provider=provider)


def main() -> None:
    agent = Agent(build_model(), instructions="You are a concise assistant.")
    result = agent.run_sync("In one sentence: what is llama.cpp?")
    print(result.output)