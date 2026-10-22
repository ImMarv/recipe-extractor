import json
from pathlib import Path

import pytest

from src.adapters.video.abc_base_scraper import BaseScraper


class YTDLPDummy(BaseScraper):
    def __init__(self, responses):
        self.responses = responses

    def extract_description(self, url: str) -> dict:
        info_dict = self.responses
        return {
            "title": info_dict.get("title", ""),
            "description": info_dict.get("description", ""),
            "uploader": info_dict.get("uploader", ""),
            "upload_date": info_dict.get("upload_date", ""),
        }

    def extract_audio(self, url: str, output_path: str) -> None:
        pass

    def extract_comments(self, url: str) -> list[dict]:
        return [
            {
                "author": comment.get("author", ""),
                "text": comment.get("text", ""),
                "like_count": comment.get("like_count", 0),
            }
            for comment in self.responses.get("comments", [])
        ]


# Load test cases from adapter_cases.json
def _load_cases():
    candidate = Path(__file__).with_name("adapter_cases.json")
    if candidate.exists():
        raw_cases = json.loads(candidate.read_text(encoding="utf-8"))
        if isinstance(raw_cases, dict):
            raw = raw_cases["cases"]
            return list(raw)
    raise FileNotFoundError(
        f"Test cases file not found at {candidate}, expected to find adapter_cases.json in the same directory as this test file."
    )


@pytest.mark.parametrize("cases", _load_cases())
def test_extract_description_ytdlp(cases):
    adaptor = YTDLPDummy(cases["response"])
    result = adaptor.extract_description(cases["url"])
    assert result == cases["expected"]


@pytest.mark.parametrize(
    "cases",
    [case for case in _load_cases() if case["response"].get("comments")],
)
def test_extract_comments_ytdlp(cases):
    adaptor = YTDLPDummy(cases["response"])
    result = adaptor.extract_comments(cases["url"])
    assert result == cases["expected_comments"]