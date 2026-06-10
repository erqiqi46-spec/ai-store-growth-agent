from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from app.ai.providers.config import LLMConfig
from app.ai.providers.deepseek import DeepSeekProvider
from app.ai.providers.factory import LLMProviderFactory
from app.ai.providers.mock import MockLLMProvider
from app.ai.providers.openai_provider import OpenAIProvider


def run() -> None:
    mock = LLMProviderFactory.from_config(LLMConfig(provider="deepseek", api_key="", model="deepseek-chat"))
    assert isinstance(mock, MockLLMProvider)
    assert "mock-local" in mock.generate("hello")
    assert mock.generate_json("hello", {"type": "object"})["mock"] is True

    deepseek = LLMProviderFactory.from_config(
        LLMConfig(
            provider="deepseek",
            api_key="test-key",
            base_url="https://api.deepseek.com",
            model="deepseek-chat",
        )
    )
    assert isinstance(deepseek, DeepSeekProvider)
    assert deepseek.model == "deepseek-chat"

    openai = LLMProviderFactory.from_config(
        LLMConfig(
            provider="openai",
            api_key="test-key",
            base_url="https://api.openai.com",
            model="gpt-4.1-mini",
        )
    )
    assert isinstance(openai, OpenAIProvider)


if __name__ == "__main__":
    run()
    print("Provider smoke tests passed.")
