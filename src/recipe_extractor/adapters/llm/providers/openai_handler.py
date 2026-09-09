from __future__ import annotations

from importlib import import_module
from typing import Any
from ..dto import Recipe
from openai import OpenAI, APIError, OpenAIError, RateLimitError
from ..generic_llm_handler import BaseLLMHandler


class OpenAIHandler(BaseLLMHandler):
    """OpenAI-backed implementation of the recipe normalizer."""

    def __init__(self, client: OpenAI | None = None, model: str = "") -> None:
        self.client = client or OpenAI()
        self.model = model

    async def _make_request(self, *, transcript: str, system_prompt: str) -> Any:
        """Send the request to the backing LLM and return the raw response payload."""

        response = self.client.responses.parse(
            model=self.model,
            input=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": f"<source_content>{transcript}</source_content>",
                },
            ],
            text_format=Recipe,
        )
        return response
