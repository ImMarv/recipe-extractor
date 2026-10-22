from __future__ import annotations

from typing import Any

from openai import OpenAI

from ...normalizer import Normalizer
from ..dto import RecipeData


class OpenAIHandler(Normalizer):
    """OpenAI-backed implementation of the recipe normalizer."""

    def __init__(self, client: OpenAI | None = None, model: str = "") -> None:
        self.client = client or OpenAI()
        self.model = model

    async def _make_request(self, *, intake: str, system_prompt: str) -> Any:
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
                    "content": f"<source_content>{intake}</source_content>",
                },
            ],
            text_format=RecipeData,
        )
        return response
