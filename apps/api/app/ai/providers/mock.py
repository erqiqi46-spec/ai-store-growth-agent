from __future__ import annotations

from typing import Any


class MockLLMProvider:
    name = "mock"
    model = "mock-local"

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
    ) -> str:
        del system_prompt, temperature
        short = prompt.strip().replace("\n", " ")[:80]
        return f"[mock-local] {short or 'demo response'}"

    def generate_json(
        self,
        prompt: str,
        schema: dict,
        system_prompt: str | None = None,
    ) -> dict[str, Any]:
        del system_prompt
        return {
            "provider": self.name,
            "model": self.model,
            "mock": True,
            "prompt_preview": prompt.strip().replace("\n", " ")[:120],
            "schema_keys": list(schema.keys()),
        }
