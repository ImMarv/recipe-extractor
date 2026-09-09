from __future__ import annotations

from typing import Any

import ollama

from ..generic_llm_handler import BaseLLMHandler


class OllamaHandler(BaseLLMHandler):
    """Ollama-backed implementation of the recipe normalizer."""

    def __init__(self, client=None, model: str = "qwen2.5:3b") -> None:
        super().__init__()
        self.client = client or ollama
        self.model = model or "qwen2.5:3b"

    def _make_request(self, *, transcript: str, system_prompt: str) -> Any:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"<source_content>{transcript}</source_content>"},
        ]
        response = self.client.chat(
            model=self.model,
            messages=messages,
            stream=False,
            format="json",
        )
        content = response.get("message", {}).get("content")
        if isinstance(content, list):
            return "".join(part.get("text", "") for part in content if isinstance(part, dict))
        return content

    def _extract_structured_output(self, raw_response: Any) -> Any:
        if isinstance(raw_response, dict):
            return raw_response.get("message", {}).get("content") or raw_response
        return raw_response

    def _transient_errors(self) -> tuple[type[Exception], ...]:
        return (ConnectionError, TimeoutError, OSError)
