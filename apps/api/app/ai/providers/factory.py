from __future__ import annotations

from app.ai.providers.base import LLMProvider
from app.ai.providers.config import LLMConfig
from app.ai.providers.deepseek import DeepSeekProvider
from app.ai.providers.doubao import DoubaoProvider
from app.ai.providers.glm import GLMProvider
from app.ai.providers.kimi import KimiProvider
from app.ai.providers.mock import MockLLMProvider
from app.ai.providers.openai_provider import OpenAIProvider
from app.ai.providers.qwen import QwenProvider


class LLMProviderFactory:
    @classmethod
    def from_settings(cls, settings=None) -> LLMProvider:
        if settings is None:
            from app.core.config import get_settings

            settings = get_settings()
        settings = settings or get_settings()
        config = cls.config_from_settings(settings)
        return cls.from_config(config)

    @classmethod
    def config_from_settings(cls, settings) -> LLMConfig:
        provider = (settings.llm_provider or "deepseek").lower()
        if provider == "openai":
            return LLMConfig(provider=provider, api_key=settings.openai_api_key, base_url=settings.openai_base_url or "https://api.openai.com", model=settings.openai_model)
        if provider == "qwen":
            return LLMConfig(provider=provider, api_key=settings.qwen_api_key, base_url=settings.qwen_base_url, model=settings.qwen_model)
        if provider == "doubao":
            return LLMConfig(provider=provider, api_key=settings.doubao_api_key, base_url=settings.doubao_base_url, model=settings.doubao_model)
        if provider == "kimi":
            return LLMConfig(provider=provider, api_key=settings.kimi_api_key, base_url=settings.kimi_base_url, model=settings.kimi_model)
        if provider == "glm":
            return LLMConfig(provider=provider, api_key=settings.glm_api_key, base_url=settings.glm_base_url, model=settings.glm_model)
        return LLMConfig(provider="deepseek", api_key=settings.deepseek_api_key, base_url=settings.deepseek_base_url, model=settings.deepseek_model)

    @classmethod
    def from_config(cls, config: LLMConfig) -> LLMProvider:
        if not config.api_key:
            return MockLLMProvider()
        base_url = config.base_url or ""
        if config.provider == "deepseek":
            return DeepSeekProvider(config.api_key, base_url or "https://api.deepseek.com", config.model)
        if config.provider == "openai":
            return OpenAIProvider(config.api_key, base_url or "https://api.openai.com", config.model)
        if config.provider == "qwen":
            return QwenProvider(config.api_key, base_url, config.model)
        if config.provider == "doubao":
            return DoubaoProvider(config.api_key, base_url, config.model)
        if config.provider == "kimi":
            return KimiProvider(config.api_key, base_url or "https://api.moonshot.cn", config.model)
        if config.provider == "glm":
            return GLMProvider(config.api_key, base_url, config.model)
        return MockLLMProvider()
