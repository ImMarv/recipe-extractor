from typing import Any

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError

from ..abc_base_scraper import BaseScraper


class YtDlpAdaptor(BaseScraper):
    """Adapter for yt-dlp library to extract metadata and audio from video URLs"""

    def extract_description(self, url: str) -> dict:
        ydl_opts: dict[str, Any] = {
            "quiet": True,
            "skip_download": True,
            "js-runtimes": ["node", "deno", "quickjs"],
        }
        try:
            with YoutubeDL(ydl_opts) as ydl:  # type: ignore
                info_dict = ydl.extract_info(url, download=False)
                return {
                    "title": info_dict.get("title", ""),
                    "description": info_dict.get("description", ""),
                    "uploader": info_dict.get("uploader", ""),
                    "upload_date": info_dict.get("upload_date", ""),
                }
        except DownloadError as e:
            raise RuntimeError(f"Failed to extract metadata: {e}") from e

    def extract_audio(self, url: str, output_path: str) -> None:
        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": output_path,
            "quiet": True,
            "extractor_args": {"youtube": {"player_client": ["web", "android", "tv"]}},
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ],
            "postprocessor_args": {"ffmpeg": ["-ac", "1"]},
        }
        with YoutubeDL(ydl_opts) as ydl:  # type: ignore
            ydl.download([url])

    def extract_comments(self, url: str) -> list[dict]: # tests needed
        ydl_opts = {
            "quiet": True,
            "skip_download": True,
            "extractor_args": {
                "youtube": {
                    "player_client": ["web", "android", "tv"]},
                    "max_comments": [5, 0],
            "getcomments": True,
            },
            "js-runtimes": ["node", "deno", "quickjs"]
        }
        # check what extractor is being used
        try:
            with YoutubeDL(ydl_opts) as ydl:  # type: ignore
                info_dict = ydl.extract_info(url, download=False)
                comments = info_dict.get("comments", [])
                # check individual comment like count
                return [
                    {
                        "author": comment.get("author", ""),
                        "text": comment.get("text", ""),
                        "like_count": comment.get("like_count", 0),
                    }
                    for comment in comments
                ]
        except DownloadError as e:
            raise RuntimeError(f"Failed to extract comments: {e}") from e
