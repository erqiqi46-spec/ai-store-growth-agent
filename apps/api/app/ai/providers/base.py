from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Protocol


class LLMProvider(Protocol):
    name: str
    model: str

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
    ) -> str:
        ...

    def generate_json(
        self,
        prompt: str,
        schema: dict,
        system_prompt: str | None = None,
    ) -> dict:
        ...


class OpenAICompatibleProvider:
    name = "compatible"

    def __init__(self, api_key: str, base_url: str, model: str) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
    ) -> str:
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt or "You are a helpful assistant."},
                {"role": "user", "content": prompt},
            ],
            "temperature": temperature,
        }
        data = self._post_chat_completions(payload)
        return self._extract_text(data)

    def generate_json(
        self,
        prompt: str,
        schema: dict,
        system_prompt: str | None = None,
    ) -> dict:
        json_system_prompt = (
            (system_prompt or "You are a helpful assistant.")
            + "\nReturn only valid JSON. Do not wrap it in markdown."
        )
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": json_system_prompt},
                {
                    "role": "user",
                    "content": json.dumps({"prompt": prompt, "schema": schema}, ensure_ascii=False),
                },
            ],
            "temperature": 0.2,
            "response_format": {"type": "json_object"},
        }
        data = self._post_chat_completions(payload)
        text = self._extract_text(data)
        try:
            parsed = json.loads(text)
            return parsed if isinstance(parsed, dict) else {"result": parsed}
        except json.JSONDecodeError:
            return {"text": text}

    def _post_chat_completions(self, payload: dict) -> dict:
        req = urllib.request.Request(
            url=f"{self.base_url}/v1/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="ignore")
            raise RuntimeError(f"{self.name} HTTP error {exc.code}: {body}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"{self.name} request failed: {exc.reason}") from exc

    def _extract_text(self, data: dict) -> str:
        choices = data.get("choices") or []
        if choices:
            message = choices[0].get("message") or {}
            content = message.get("content")
            if isinstance(content, str):
                return content
        return json.dumps(data, ensure_ascii=False)
