from ..intake.helpers.intake_helpers import IntakeState
from ..intake.service import IntakeService
from ..normalization.service import NormalizerService


class PipelineService:
    """Service responsible for orchestrating the pipeline of processing a recipe intake."""
    
    def __init__(self, intake_service: IntakeService, normalizer_service: NormalizerService):
        self.intake_service = intake_service
        self.normalizer = normalizer_service

    def process_intake(self, url):
        """
        Process the intake from the given URL and determine its state.

        Args:
            url (str): The URL to process.    
        """
        # Extract from the intake
        state = self.intake_service.process_intake(url)

        if state == IntakeState.PASS:
            # If the intake is a recipe, normalize it
            normalized_recipe = self.normalizer.init_normalization(url)
            return {"state": state.value, "normalized_recipe": normalized_recipe}
        if state in (IntakeState.REJECT, IntakeState.DOUBT):
            # If the intake is not a recipe or is doubtful, return the state
            return {"state": state.value}

        return {"state": state.value}