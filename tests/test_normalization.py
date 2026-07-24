from __future__ import annotations

from src.recipe_extractor.adapters.llm.dto import RecipeItem
from src.recipe_extractor.modules.normalization.normalizer import Normalizer
from src.recipe_extractor.modules.normalization.service import NormalizerService


class DummyNormalizer(Normalizer):
    def __init__(self, responses):
        self.responses = iter(responses)
        self.calls = []

    def _make_request(self, *, transcript: str, system_prompt: str):
        self.calls.append((transcript, system_prompt))
        value = next(self.responses)
        if isinstance(value, Exception):
            raise value
        return value


def test_normalizer_service_delegates_to_normalizer():
    normalizer = DummyNormalizer([
        '{"title":"Brownies","ingredients":[],"equipment":[],"instructions":[]}',
    ])
    service = NormalizerService(normalizer)

    recipe = service.normalize_recipe("Mix the ingredients.")

    assert isinstance(recipe, RecipeItem)
    assert recipe.title == "Brownies"
    assert normalizer.calls[0][0] == "Mix the ingredients."

def test_normalizer_retries_before_succeeding():
    normalizer = DummyNormalizer([
        ValueError("temporary failure"),
        '{"title":"Soup","ingredients":[],"equipment":[],"instructions":[]}',
    ])

    recipe = normalizer.normalize_recipe("Make soup.")

    assert recipe.title == "Soup"
    assert len(normalizer.calls) == 2