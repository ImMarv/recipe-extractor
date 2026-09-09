from __future__ import annotations

from .normalizer import Normalizer
from ...adapters.llm.dto import RecipeItem


class NormalizerService:
    def __init__(self, normalizer: Normalizer):
        self.normalizer = normalizer

    def normalize_recipe(self, transcript: str) -> RecipeItem:
        return self.normalizer.normalize_recipe(transcript)