from enum import Enum


class NormalizerEnum(str, Enum):
    OLLAMA = "ollama"
    OPENAI = "openai"
    NONE = "none"
