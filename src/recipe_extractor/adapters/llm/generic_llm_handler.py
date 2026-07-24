from abc import ABC, abstractmethod
from typing import Any

class BaseLLMHandler(ABC):
    """
    Shared base for LLM-backed normalizers.
    """
    @abstractmethod
    def _make_request(self, *, transcript: str, system_prompt: str) -> Any:
        """Send the request to the backing LLM and return the raw response payload."""