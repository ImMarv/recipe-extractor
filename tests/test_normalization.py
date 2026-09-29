﻿from __future__ import annotations

import json
from pathlib import Path

import ollama
import pytest

from recipe_extractor.modules.normalization.normalizer_tools.dto import RecipeItem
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


class OllamaNormalizer(Normalizer):
    def __init__(self, model: str):
        self.model = model
        self.calls = []

    def _make_request(self, *, transcript: str, system_prompt: str):
        self.calls.append((transcript, system_prompt))
        response = ollama.chat(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"<source_content>{transcript}</source_content>"},
            ],
            stream=False,
            format="json",
        )
        content = response.get("message", {}).get("content")
        if isinstance(content, list):
            return "".join(part.get("text", "") for part in content if isinstance(part, dict))
        return content


def _normalize_fixture_case(raw_case):
    expected = raw_case.get("expected")
    if expected is None:
        raise ValueError(f"Fixture case missing expected payload: {raw_case!r}")

    normalized_expected = json.loads(json.dumps(expected, ensure_ascii=False))
    for ingredient in normalized_expected.get("ingredients") or []:
        if isinstance(ingredient, dict) and "yield_amount" in ingredient and "yield" not in ingredient:
            ingredient["yield"] = ingredient.pop("yield_amount")

    return {
        "name": raw_case.get("name") or raw_case.get("recipe") or raw_case.get("transcription") or "case",
        "recipe": raw_case.get("recipe") or raw_case.get("transcription") or "",
        "expected": normalized_expected,
    }


def _load_cases():
    candidate = Path(__file__).with_name("normalization_cases.json")
    if candidate.exists():
        raw_cases = json.loads(candidate.read_text(encoding="utf-8"))
        return [_normalize_fixture_case(case) for case in raw_cases]
    raise FileNotFoundError("No normalization fixture file found in tests/; expected normalization_cases.json or normaliztion_llm_cases.json")


def _assert_recipe_matches(actual: RecipeItem, expected: dict):
    expected_model = RecipeItem.model_validate(expected)
    assert actual.model_dump(by_alias=True, exclude_none=True) == expected_model.model_dump(by_alias=True, exclude_none=True)


def _require_ollama():
    try:
        ollama.list()
    except Exception as exc:  # pragma: no cover - environment guard
        raise AssertionError(
            "Ollama is not running in the current uv environment. Start it with `uv run ollama serve` "
            "or `ollama serve` before running the normalizer prompt validation."
        ) from exc


def test_normalizer_service_delegates_to_normalizer():
    normalizer = DummyNormalizer([
        '{"is_recipe": true, "title": "Brownies", "ingredients": [], "equipment": [], "instructions": []}',
    ])
    service = NormalizerService(normalizer)

    recipe = service.init_normalization("Mix the ingredients.")

    assert isinstance(recipe, RecipeItem)
    assert recipe.title == "Brownies"
    assert normalizer.calls[0][0] == "Mix the ingredients."


def test_normalizer_retries_before_succeeding():
    normalizer = DummyNormalizer([
        ValueError("temporary failure"),
        '{"is_recipe": true, "title": "Soup", "ingredients": [], "equipment": [], "instructions": []}',
    ])

    recipe = normalizer.normalize_recipe("Make soup.")

    assert recipe.title == "Soup"
    assert len(normalizer.calls) == 2


@pytest.mark.parametrize(
    "case",
    _load_cases(),
    ids=lambda item: item.get("name") or item.get("recipe") or item.get("transcription") or "case",
)
def test_fixture_cases_validate_recipe_normalization(case):
    normalizer = DummyNormalizer([json.dumps(case["expected"], ensure_ascii=False)])
    recipe = normalizer.normalize_recipe(case["recipe"])
    _assert_recipe_matches(recipe, case["expected"])


@pytest.mark.skipif(not hasattr(ollama, "chat"), reason="Ollama Python client is unavailable")
def test_ollama_normalizer_prompt_works_for_recipe_text():
    _require_ollama()

    normalizer = OllamaNormalizer(model="gemma3:4b-it-qat") #note: this should change to a simpler model. hardcoded for now for ease of use.
    transcript = (
        "Title: Best Brownies. Ingredients: 2 cups flour, 1 cup cocoa powder, 2 eggs, 1 cup water. "
        "Instructions: Mix the dry ingredients. Add the wet ingredients. Bake at 350°F for 25 minutes."
    )

    recipe = normalizer.normalize_recipe(transcript)

    assert isinstance(recipe, RecipeItem)
    assert recipe.is_recipe is True
    assert recipe.title is not None and recipe.title.lower().startswith("best")
    assert recipe.ingredients
    assert recipe.instructions