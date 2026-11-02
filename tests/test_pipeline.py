from src.modules.intake.helpers.intake_helpers import IntakeState
from src.modules.normalization.normalizer_tools.dto import RecipeData, RecipeItem
from src.modules.pipeline.pipeline_service import PipelineService


class FakeIntakeService:
    def __init__(self, state: IntakeState, intake: RecipeData):
        self.state = state
        self.intake = intake

    def get_state(self, url: str) -> IntakeState:
        return self.state

    def get_intake(self, url: str) -> RecipeData:
        return self.intake


class FakeNormalizerService:
    def __init__(self, recipe: RecipeItem):
        self.recipe = recipe
        self.received = None

    def init_normalization(self, intake: RecipeData) -> RecipeItem:
        self.received = intake
        return self.recipe


def test_pipeline_serializes_typed_recipe_result():
    normalizer = FakeNormalizerService(RecipeItem(title="Soup"))
    pipeline = PipelineService(
        intake_service=FakeIntakeService(
            IntakeState.PASS,
            RecipeData(url="https://example.com", description="Make soup."),
        ),
        normalizer_service=normalizer,
    )

    assert pipeline.init_intake_pipeline("https://example.com") == {
        "state": "pass",
        "recipe": {
            "is_recipe": True,
            "title": "Soup",
            "ingredients": [],
            "equipment": [],
            "instructions": [],
        },
    }
    assert normalizer.received == RecipeData(
        url="https://example.com", description="Make soup."
    )


def test_pipeline_serializes_non_recipe_state_without_recipe():
    pipeline = PipelineService(
        intake_service=FakeIntakeService(
            IntakeState.REJECT, RecipeData(url="https://example.com")
        ),
        normalizer_service=FakeNormalizerService(RecipeItem()),
    )

    assert pipeline.init_intake_pipeline("https://example.com") == {"state": "reject"}
