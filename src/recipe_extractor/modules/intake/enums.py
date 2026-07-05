from enum import Enum

class IntakeState(Enum):
    """Enum representing the possible states of an intake process."""
    PASS = "pass"
    REJECT = "reject"
    DOUBT = "doubt"