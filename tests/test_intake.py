import pytest

from src.adapters.video.abc_base_scraper import BaseScraper
from src.modules.intake import service as intake_service_module
from src.modules.intake.helpers.intake_helpers import IntakeState
from src.modules.intake.service import IntakeService
from src.modules.normalization.normalizer_tools.dto import (
    RecipeData,
    VideoComment,
    VideoIntake,
    VideoMetadata,
)


class StubScraper(BaseScraper):
    def __init__(self, intake: VideoIntake):
        self.intake = intake

    def extract_intake(self, url: str) -> VideoIntake:
        return self.intake

    def extract_description(self, url: str) -> VideoMetadata:
        return self.intake.metadata

    def extract_audio(self, url: str, output_path: str) -> None:
        pass

    def extract_comments(self, url: str) -> list[VideoComment]:
        return self.intake.comments


class StubHelper:
    def intake_is_recipe(self, text: str) -> IntakeState:
        return (
            IntakeState.PASS
            if text in {"A full recipe comment"}
            else IntakeState.REJECT
        )


@pytest.fixture
def mocked_intake_helper(monkeypatch):
    monkeypatch.setattr(intake_service_module, "IntakeHelper", StubHelper)


def test_get_intake_returns_description_and_qualifying_comments(
    mocked_intake_helper,
):
    url = "https://example.com/video"
    intake = VideoIntake(
        metadata=VideoMetadata(description="Video description"),
        comments=[
            VideoComment(text="A full recipe comment"),
            VideoComment(text="Not a recipe comment"),
        ],
    )

    result = IntakeService(StubScraper(intake)).get_intake(url)

    assert result == RecipeData(
        url=url,
        description="Video description",
        comments="A full recipe comment",
    )


def test_get_intake_returns_none_comments_when_no_comments(
    mocked_intake_helper,
):
    url = "https://example.com/video"
    intake = VideoIntake(metadata=VideoMetadata(description="Video description"))

    result = IntakeService(StubScraper(intake)).get_intake(url)

    assert result == RecipeData(url=url, description="Video description")


def test_get_intake_returns_url_only_for_empty_response(mocked_intake_helper):
    url = "https://example.com/video"
    intake = VideoIntake(metadata=VideoMetadata())

    result = IntakeService(StubScraper(intake)).get_intake(url)

    assert result == RecipeData(url=url)


@pytest.mark.parametrize(
    ("comment_text", "expected_comments"),
    [
        (
            (
                "Black Dill Dough Burger120 ml milk, 5g yeast, 320g flour, "
                "10g charcoal, 2 eggs, 30g butter, 2g salt, 40g sugar"
            ),
            (
                "Black Dill Dough Burger120 ml milk, 5g yeast, 320g flour, "
                "10g charcoal, 2 eggs, 30g butter, 2g salt, 40g sugar"
            ),
        ),
        ("I like to eat trains bro #food #trains #foodie", None),
    ],
)
def test_get_intake_uses_real_helper_for_comment_filtering(
    comment_text,
    expected_comments,
):
    url = "https://example.com/video"
    intake = VideoIntake(
        metadata=VideoMetadata(description="Video description"),
        comments=[VideoComment(text=comment_text)],
    )

    result = IntakeService(StubScraper(intake)).get_intake(url)

    assert result == RecipeData(
        url=url,
        description="Video description",
        comments=expected_comments,
    )