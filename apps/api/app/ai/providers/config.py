from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LLMConfig:
    provider: str = "deepseek"
    api_key: str | None = None
    base_url: str | None = None
    model: str = "deepseek-chat"
