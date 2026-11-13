from abc import ABC, abstractmethod

from ...modules.normalization.normalizer_tools.dto import (
    VideoComment,
    VideoIntake,
    VideoMetadata,
)


class BaseScraper(ABC):
    """Abstract class for yt-dlp adapters"""

    @abstractmethod
    def extract_intake(self, url: str) -> VideoIntake:
        """_summary_

        Args:
            url (str): The video url to extract the description from

        Returns:
            VideoIntake: The extracted video metadata
        """

    @abstractmethod
    def extract_description(self, url: str) -> VideoMetadata:
        """Extracts description from the defined url

        Args:
            url (str): The video url to extract the description from

        Returns:
            VideoMetadata: The extracted video metadata
        """

    @abstractmethod
    def extract_audio(self, url: str, output_path: str) -> None:
        """Extraction of the audio from the video url

        Args:
            url (str): The video url to extract audio from
            output_path (str): The path where the extracted audio will be saved
        """

    @abstractmethod
    def extract_comments(self, url: str) -> list[VideoComment]:
        """Extracts comments from the defined url

        Args:
            url (str): The video url to extract comments from
        Returns:
            list[VideoComment]: The extracted comments
        """
