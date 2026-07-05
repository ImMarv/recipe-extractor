"""
Recipe Extractor - Main entry point
"""

from pathlib import Path
import sys


if __package__ is None or __package__ == "":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


try:
    from recipe_extractor.adapters.video.ytdlp.ytdlp_adaptor import YtDlpAdaptor
except ImportError as e:
    YtDlpAdaptor = None
    print(f"Adaptor import failed: {e}")


def test_adaptor():
    if YtDlpAdaptor is None:
        print("Adaptor import failed: YtDlpAdaptor not available")
        return False

    try:
        adaptor = YtDlpAdaptor()
        print("Testing adaptor...")
        if adaptor.extract_description("https://youtube.com/shorts/FvBoOxW2vDg?si=vKD_6UjL5J41TGV5"):
            print("Passed: Description extraction successful")
        elif adaptor.extract_audio("https://youtube.com/shorts/FvBoOxW2vDg?si=vKD_6UjL5J41TGV5", "test_audio.mp3"):
            print("Passed: Audio extraction successful")
        return True
    except Exception as e:
        print(f"Adaptor test failed: {e}")
        return False


def main():
    """Main entry point"""
    print("Recipe Extractor")
    print("-" * 40)
    
    # Test adaptor
    if test_adaptor():
        print("Adaptor is ready to use")
    else:
        print("Adaptor initialization failed")


if __name__ == "__main__":
    main()
