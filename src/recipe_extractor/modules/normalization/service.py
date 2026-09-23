from __future__ import annotations

from .normalizer import Normalizer
from ...adapters.llm.dto import RecipeItem


class NormalizerService:
    def __init__(self, normalizer: Normalizer):
        self.normalizer = normalizer

    def init_normalization(
        self,
        transcript: str | None = None,
        description: str | None = None,
        **kwargs
    ) -> RecipeItem:
        """_summary_

        Args:
            transcript (str | None, optional): _description_. Defaults to None.
            description (str | None, optional): _description_. Defaults to None.
            system_prompt (str | None, optional): _description_. Defaults to None.
            max_retries (int, optional): _description_. Defaults to 3.

        Raises:
            ValueError: _description_

        Returns:
            RecipeItem: _description_
        """
        if transcript is None and description is None:
            raise ValueError("Either transcript or description must be provided.")
        if transcript is None:
            transcript = description if description is not None else ""
        return self.normalizer.normalize_recipe(transcript)