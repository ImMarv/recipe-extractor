import joblib
from ...adapters.video.abc_base_scraper import BaseScraper
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import TfidfVectorizer
from .helpers.intake_helpers import IntakeHelper


class IntakeService:
    """In charge of handling the audio intake process, validating the input, and delegating the transcription and translation tasks to the appropriate services.
    """

    def __init__(self, audio_scraper: BaseScraper):
        self.audio_scraper = audio_scraper

    def get_state(self, url: str):
        """Determine the state of the intake based on the extracted description.

        Args:
            url (str): The URL to process.

        Returns:
            str: The classification tier ('pass', 'reject', 'doubt')
        """
        helper = IntakeHelper()
        raw_intake = self.audio_scraper.extract_description(url)
        intake = raw_intake.get("description", "")
        state = helper.intake_is_recipe(intake)
        return state
    
    def get_intake(self, url: str):
        """Verify the intake and determine if it needs further processing.

        Args:
            intake (str): The intake string

        Returns:
            str: The classification tier ('pass', 'reject', 'doubt')
        """
        helper = IntakeHelper()

        raw_intake = self.audio_scraper.extract_description(url)
        intake = raw_intake.get("description", "")
        return intake