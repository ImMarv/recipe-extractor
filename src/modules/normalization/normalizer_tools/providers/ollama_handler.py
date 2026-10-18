from __future__ import annotations

from typing import Any

import ollama

from ...normalizer import Normalizer


class OllamaHandler(Normalizer):
    """Ollama-backed implementation of the recipe normalizer."""

    def __init__(self, client=None, model: str = "qwen2.5:0.5b") -> None:
        self.client = client or ollama
        self.model = model or "qwen2.5:0.5b"

    def _make_request(self, *, intake: str, system_prompt: str) -> Any:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"<source_content>{intake}</source_content>"},
        ]
        response = self.client.chat(
            model=self.model,
            messages=messages,
            stream=False,
            format="json",
        )
        content = response.get("message", {}).get("content")
        if isinstance(content, list):
            return "".join(
                part.get("text", "") for part in content if isinstance(part, dict)
            )
        return content

    def _transient_errors(self) -> tuple[type[Exception], ...]:
        return (ConnectionError, TimeoutError, OSError)
