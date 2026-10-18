from ..adapters.video.ytdlp.ytdlp_adaptor import YtDlpAdaptor
from ..modules.normalization.normalizer_tools.providers.ollama_handler import (
    OllamaHandler,
)
from .normalizer_enum import NormalizerEnum
from .scraper_enum import ScraperEnum


def build_scraper(choice: ScraperEnum):
    """Builds and returns a scraper instance based on the provided choice."""
    if choice == ScraperEnum.YTDLP:
        return YtDlpAdaptor()
    else:
        raise ValueError(f"Unsupported scraper choice: {choice}")


def build_normalizer(choice: NormalizerEnum):
    """Builds and returns a normalizer instance based on the provided choice."""
    if choice == NormalizerEnum.OLLAMA:
        return OllamaHandler()
    elif choice == NormalizerEnum.OPENAI:
        # Placeholder for OpenAI normalizer implementation
        raise NotImplementedError("OpenAI normalizer is not implemented yet.")
    else:
        raise ValueError(f"Unsupported normalizer choice: {choice}")
