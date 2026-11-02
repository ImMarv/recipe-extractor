from ..intake.helpers.intake_helpers import IntakeState
from ..intake.service import IntakeService
from ..normalization.normalizer_tools.dto import PipelineResult
from ..normalization.service import NormalizerService


class PipelineService:
    """Service responsible for orchestrating the pipeline of processing a recipe intake."""

    def __init__(
        self, intake_service: IntakeService, normalizer_service: NormalizerService
    ):
        self.intake_service = intake_service
        self.normalizer = normalizer_service

    def init_intake_pipeline(self, url: str) -> dict[str, object]:
        """
        Process the intake from the given URL and determine its state.

        Args:
            url (str): The URL to process.
        """
        # Extract from the intake
        state = self.intake_service.get_state(url)

        if state == IntakeState.PASS:
            # If the intake is a recipe, normalize it
            raw_intake = self.intake_service.get_intake(url)
            normalized_recipe = self.normalizer.init_normalization(
                raw_intake
            )
            result = PipelineResult(state=state.value, recipe=normalized_recipe)
            return result.model_dump(mode="json", exclude_none=True)
        if state in (IntakeState.REJECT, IntakeState.DOUBT):
            # If the intake is not a recipe or is doubtful, return the state
            return PipelineResult(state=state.value).model_dump(
                mode="json", exclude_none=True
            )

        return PipelineResult(state=state.value).model_dump(
            mode="json", exclude_none=True
        )
