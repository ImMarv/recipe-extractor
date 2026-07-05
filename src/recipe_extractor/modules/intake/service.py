import joblib
from .enums import IntakeState
from ...adapters.video.abc_base_scraper import BaseScraper
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import TfidfVectorizer
from .helpers.intake_helpers import IntakeHelper

#region Enums


#endregion

class IntakeService:
    """In charge of handling the audio intake process, validating the input, and delegating the transcription and translation tasks to the appropriate services.
    """

    def __init__(self, audio_scraper: BaseScraper):
        self.audio_scraper = audio_scraper
    
    def process_intake(self, url: str, intake: str):
        """Verify the intake and determine if it needs further processing.

        Args:
            intake (str): The intake string

        Returns:
            str: The classification tier ('pass', 'reject', 'doubt')
        """
        helper = IntakeHelper()

        raw_intake = self.audio_scraper.extract_description(url)
        intake = raw_intake.get("description", "")
        state = helper.intake_is_recipe(intake)
        match state: # placeholder, each case will send the intake to a different service for further processing
            case IntakeState.PASS:
                return "pass" # If all is good, it can be set straight to llm for formatting and extraction
    
            case IntakeState.REJECT:
                return "reject"

            case IntakeState.DOUBT:
                return "doubt"

        return IntakeState.DOUBT