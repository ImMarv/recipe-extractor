from ...adapters.video.abc_base_scraper import BaseScraper
from ..normalization.normalizer_tools.dto import RecipeData
from .helpers.intake_helpers import IntakeHelper, IntakeState


class IntakeService:
    """In charge of handling the audio intake process, validating the input, and delegating the transcription and translation tasks to the appropriate services."""

    def __init__(self, audio_scraper: BaseScraper):
        self.audio_scraper = audio_scraper

    def get_state(self, url: str) -> IntakeState:
        """Determine the state of the intake based on the extracted description.

        Args:
            url (str): The URL to process.

        Returns:
            str: The classification tier ('pass', 'reject', 'doubt')
        """
        helper = IntakeHelper()
        raw_intake = self.get_intake(url)
        intake = []
        if raw_intake.description:
            intake.append(raw_intake.description)
        if raw_intake.comments:
            intake.append(raw_intake.comments)
        state = helper.intake_is_recipe("\n".join(intake))
        return state

    def get_intake(self, url: str) -> RecipeData:
        """Verify the intake and determine if it needs further processing.

        Args:
            intake (str): The intake string

        Returns:
            RecipeData: The typed intake payload ('pass', 'reject', 'doubt')
        """
        helper = IntakeHelper()
        extracted = self.audio_scraper.extract_intake(url)
        metadata = extracted.metadata

        checked_comments = "\n".join(
            comment.text
            for comment in extracted.comments
            if helper.intake_is_recipe(comment.text) is IntakeState.PASS
            and extracted.comments is not None
        )

        return RecipeData(
            url=url,
            description=metadata.description or None,
            comments=checked_comments or None,
        )
