from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from ...adapters.llm.dto import RecipeItem

class Normalizer(ABC):
    """Abstract normalizer for turning transcript text into structured recipes."""

    default_system_prompt = (
        "You will be provided with messy text originating from various internet sources, "
        "primarily videos and video descriptions related to food recipes, and in various "
        "languages. Assume the language is always english. Before your main task, you must "
        "confirm if what you're reading is a food recipe. If you cannot confirm that what "
        "you're reading is a food recipe, ignore it and send the number 0. Otherwise, your "
        "task is to turn the messy text into a structured JSON file with the fields title, "
        "ingredients, equipment, and instructions."
    )

    def normalize_recipe(
        self,
        transcript: str,
        *,
        system_prompt: str | None = None,
        max_retries: int = 3,
    ) -> RecipeItem:
        if not transcript or not transcript.strip():
            raise ValueError("transcript must not be empty")

        return self._call_with_retry(
            transcript=transcript.strip(),
            system_prompt=system_prompt or self.default_system_prompt,
            max_retries=max_retries,
        )

    def _call_with_retry(
        self,
        *,
        transcript: str,
        system_prompt: str,
        max_retries: int = 3,
    ) -> RecipeItem:
        last_error: Exception | None = None

        for _ in range(max_retries):
            try:
                raw_response = self._make_request(
                    transcript=transcript,
                    system_prompt=system_prompt,
                )
                return self._parse_recipe(raw_response)
            except (TypeError, ValueError) as exc:  # pragma: no cover - retry path is validated via tests
                last_error = exc

        raise RuntimeError("Failed to normalize recipe after retries") from last_error

    @abstractmethod
    def _make_request(self, *, transcript: str, system_prompt: str) -> Any:
        """Send the request to the backing LLM and return the raw response payload."""

    def _parse_recipe(self, response: Any) -> RecipeItem:
        if isinstance(response, RecipeItem):
            return response

        if response is None:
            raise ValueError("LLM response was empty")

        if isinstance(response, (bytes, bytearray)):
            response = response.decode("utf-8")

        if isinstance(response, str):
            cleaned_response = self._strip_code_fences(response.strip())
            if cleaned_response == "0":
                return RecipeItem(is_recipe=False)

            return RecipeItem.model_validate_json(cleaned_response)

        if isinstance(response, dict):
            if response.get("is_recipe", True) is False:
                return RecipeItem.model_validate(response)

            return RecipeItem.model_validate(response)

        raise TypeError(f"Unsupported LLM response type: {type(response)!r}")

    def _strip_code_fences(self, response_text: str) -> str:
        if response_text.startswith("```"):
            response_text = response_text.removeprefix("```")
            if response_text.startswith("json"):
                response_text = response_text.removeprefix("json")
            response_text = response_text.strip()

            if response_text.endswith("```"):
                response_text = response_text.removesuffix("```")

        return response_text.strip()