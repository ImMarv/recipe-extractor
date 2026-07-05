from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError
from ..abc_base_scraper import BaseScraper

class YtDlpAdaptor(BaseScraper):
    """Adapter for yt-dlp library to extract metadata and audio from video URLs"""

    def extract_description(self, url: str) -> dict:
        ydl_opts = {
            'quiet': True,
            'skip_download': True,
        }
        try: 
            with YoutubeDL(ydl_opts) as ydl:
                info_dict = ydl.extract_info(url, download=False)
                return {
                    'title': info_dict.get('title', ''),
                    'description': info_dict.get('description', ''),
                    'uploader': info_dict.get('uploader', ''),
                    'upload_date': info_dict.get('upload_date', '')
                }
        except DownloadError as e:
            raise RuntimeError(f"Failed to extract metadata: {e}") from e
        
        
    def extract_audio(self, url: str, output_path: str) -> None:
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': output_path,
            'quiet': True,
            'extractor_args': {
                'youtube': {
                    'player_client': ['web', 'android', 'tv']
                }
            },
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'postprocessor_args': {
                'ffmpeg' :['-ac', '1']
            }
        }
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

    def peek_audio(self, url: str, output_path: str) -> None:
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': output_path,
            'quiet': True,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'postprocessor_args': {
                '-ac', '1'
            }
        }