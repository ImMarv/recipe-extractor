from enum import Enum
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB


# region Enums
class IntakeState(Enum):
    """Enum representing the possible states of an intake process."""

    PASS = "pass"
    REJECT = "reject"
    DOUBT = "doubt"


# endregion


class IntakeHelper:
    """Helper class for intake related operations"""

    def __init__(self):
        """Initialize the IntakeHelper class"""
        self.model, self.vectorizer = self._load_artifacts()

    def intake_is_recipe(self, intake: str) -> IntakeState:
        """Trigger ML model to determine if the intake is a recipe or not

        Args:
            intake (str): The intake string

        Returns:
            str: The classification tier ('pass', 'reject', 'doubt')
        """
        model_input = self.vectorizer.transform([intake])
        score = self.model.predict_proba(model_input)[0][1]
        return self._classify(score)

    def _load_artifacts(self) -> tuple[MultinomialNB, TfidfVectorizer]:
        """Load the model and vectorizer from the combined artifacts file

        Returns:
            tuple: (model, vectorizer)
        """
        artifacts_path = (
            Path(__file__).resolve().parents[3] / "ml_models" / "recipe_model.joblib"
        )
        if not artifacts_path.exists():
            raise FileNotFoundError(f"Artifacts file not found at {artifacts_path}")
        artifacts = joblib.load(artifacts_path)
        return artifacts["model"], artifacts["vectorizer"]

    def _classify(self, score: float) -> IntakeState:
        """Classify the intake based on the score

        Args:
            score (float): The calculated intake score

        Returns:
            str: The classification tier ('pass', 'reject', 'doubt')
        """
        if score >= 0.69:
            return IntakeState.PASS
        elif score <= 0.45:
            return IntakeState.REJECT
        else:
            return IntakeState.DOUBT
