from abc import ABC, abstractmethod

class BaseScraper(ABC):
    """Abstract class for yt-dlp adapters"""
    @abstractmethod
    def extract_description(self, url: str) -> dict[str, str]:
        """Extracts description from the defined url

        Args:
            url (str): The video url to extract the description from

        Returns:
            dict: A dictionary containing the extracted description
        """
    
    @abstractmethod
    def extract_audio(self, url: str, output_path: str) -> None:
        """Extraction of the audio from the video url

        Args:
            url (str): The video url to extract audio from
            output_path (str): The path where the extracted audio will be saved
        """
    def peek_audio(self, url: str, output_path: str) -> None:
        """Peeks the audio from the video url without downloading it

        Args:
            url (str): The video url to peek audio from
            output_path (str): The path where the peeked audio will be saved
        """
