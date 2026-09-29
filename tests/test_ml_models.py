import json
from pathlib import Path

import pytest

from src.recipe_extractor.modules.intake.helpers.intake_helpers import IntakeHelper

JSON_PATH = Path(__file__).parent / "description_cases.json"

def load_test_cases():
    """Helper function to load cases from the JSON file safely."""
    if not JSON_PATH.exists():
        pytest.fail(f"Test data file missing! Expected it at: {JSON_PATH.resolve()}")

    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Returns a list of tuples: [("text", "expected"), ...]
    return [(case["text"], case["expected"]) for case in data]

class TestMLModels:
    """Test suite for ML model predictions"""

    @pytest.mark.parametrize("description, expected_tier", load_test_cases())
    def test_intake_is_recipe_predictions(self, description, expected_tier):
        helper = IntakeHelper()
        actual_tier = helper.intake_is_recipe(description)

        assert actual_tier.value == expected_tier, (
            f"Tier mismatch for: {description[:50]!r}... \n"
            f"Expected: {expected_tier}, Got: {actual_tier}"
        )
