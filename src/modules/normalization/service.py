from __future__ import annotations

from .normalizer import Normalizer
from .normalizer_tools.dto import RecipeItem


class NormalizerService:
    def __init__(self, normalizer: Normalizer):
        self.normalizer = normalizer

    def init_normalization(
        self,
        intake_recipe: str | None = None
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
        return self.normalizer.normalize_recipe(intake=intake_recipe)