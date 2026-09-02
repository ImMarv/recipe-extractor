from abc import ABC, abstractmethod
from typing import Any


class LLMHandlerError(Exception):
    pass


class BaseLLMHandler(ABC):
    """
    Shared base for LLM-backed normalizers.
    """

    def __init__(self, max_retries: int = 3): #todo remove magical number
        self._max_retries = max_retries

    def generate_structured(self, *, source_text: str, system_prompt: str, schema=None) -> dict: #schema is optional for now. I need to figure out how to pass it to the LLM and how to use it in the response parsing.
        """Public entrypoint used by NormalizationService. Handles shared retry
        logic, delegates provider-specific request/extraction to subclasses."""
        last_error: Exception | None = None

        for attempt in range(self._max_retries):
            try:
                raw = self._make_request(
                    transcript=source_text,
                    system_prompt=system_prompt,
                ) 
                return self._extract_structured_output(raw)
            except self._transient_errors() as e:
                last_error = e
                self._backoff(attempt)

        raise LLMHandlerError(f"Failed after {self._max_retries} attempts") from last_error

    @abstractmethod
    async def _make_request(self, *, transcript: str, system_prompt: str) -> dict:
        """Send the request to the backing LLM and return the raw response payload."""

    @abstractmethod
    def _extract_structured_output(self, raw_response: Any) -> dict:
        """Pull the structured dict out of the provider-specific raw response."""

    @abstractmethod
    def _transient_errors(self) -> tuple[type[Exception], ...]:
        """Provider-specific exception types worth retrying on (rate limit, network)."""

    def _backoff(self, attempt: int) -> None:
        import time
        time.sleep(2 ** attempt)