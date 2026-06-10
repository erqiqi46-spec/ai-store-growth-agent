from types import SimpleNamespace
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from app.ai.providers.deepseek import DeepSeekProvider
from app.ai.providers.factory import LLMProviderFactory
from app.ai.providers.mock import MockLLMProvider
from app.ai.providers.openai_provider import OpenAIProvider


def settings(**overrides):
    defaults = {
        "llm_provider": "deepseek",
        "deepseek_api_key": "",
        "deepseek_base_url": "https://api.deepseek.com",
        "deepseek_model": "deepseek-chat",
        "openai_api_key": "",
        "openai_base_url": "",
        "openai_model": "gpt-4.1-mini",
        "qwen_api_key": "",
        "qwen_base_url": "",
        "qwen_model": "qwen-plus",
        "doubao_api_key": "",
        "doubao_base_url": "",
        "doubao_model": "doubao-pro-32k",
        "kimi_api_key": "",
        "kimi_base_url": "https://api.moonshot.cn/v1",
        "kimi_model": "moonshot-v1-8k",
        "glm_api_key": "",
        "glm_base_url": "",
        "glm_model": "glm-4-flash",
    }
    defaults.update(overrides)
    return SimpleNamespace(**defaults)


def test_deepseek_without_key_uses_mock() -> None:
    provider = LLMProviderFactory.from_settings(settings(llm_provider="deepseek", deepseek_api_key=""))
    assert isinstance(provider, MockLLMProvider)


def test_deepseek_with_key_initializes_deepseek_provider() -> None:
    provider = LLMProviderFactory.from_settings(settings(llm_provider="deepseek", deepseek_api_key="test-key"))
    assert isinstance(provider, DeepSeekProvider)
    assert provider.model == "deepseek-chat"


def test_openai_with_key_initializes_openai_provider() -> None:
    provider = LLMProviderFactory.from_settings(settings(llm_provider="openai", openai_api_key="test-key"))
    assert isinstance(provider, OpenAIProvider)


def test_mock_generate_and_generate_json() -> None:
    provider = MockLLMProvider()
    assert "mock-local" in provider.generate("hello")
    result = provider.generate_json("hello", {"type": "object"})
    assert result["mock"] is True
    assert result["provider"] == "mock"


if __name__ == "__main__":
    test_deepseek_without_key_uses_mock()
    test_deepseek_with_key_initializes_deepseek_provider()
    test_openai_with_key_initializes_openai_provider()
    test_mock_generate_and_generate_json()
    print("LLM provider tests passed.")
