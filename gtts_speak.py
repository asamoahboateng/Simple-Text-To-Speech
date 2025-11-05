import io
import sys
import time
import re
import subprocess
from gtts import gTTS
from requests.exceptions import ConnectionError


DEFAULT_LANG = 'en'

def check_ffmpeg() -> bool:
    """Check if ffmpeg and ffplay are available."""
    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True, timeout=5)
        subprocess.run(['ffplay', '-version'], capture_output=True, check=True, timeout=5)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError, OSError):
        return False


def split_text_into_sentences(text: str):
    """Split text into sentences based on punctuation."""
    # Split by . ! ? and keep them attached to the sentence
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    # Remove empty segments
    return [s.strip() for s in sentences if s.strip()]


def speak_segment(segment: str, lang: str = DEFAULT_LANG):
    """Generate speech for a single segment and play it."""
    try:
        temp_file = "temp_tts.mp3"
        tts = gTTS(text=segment, lang=lang)
        tts.save(temp_file)

        subprocess.run(
            ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", temp_file],
            check=False
        )
    except ConnectionError:
        print("❌ Internet connection error — gTTS requires an active connection.")
    except Exception as e:
        print(f"❌ Error speaking segment: {e}")


def speak(text: str, lang: str = DEFAULT_LANG):
    """Speak text naturally by pausing between sentences."""
    if not check_ffmpeg():
        print("🔴 ERROR: FFmpeg or ffplay not found.")
        print("Install with: sudo apt install ffmpeg")
        return

    sentences = split_text_into_sentences(text)
    if not sentences:
        print("⚠️ No valid text to speak.")
        return

    print(f"🗣️ Speaking {len(sentences)} sentence(s)...\n")

    for i, sentence in enumerate(sentences, start=1):
        print(f"▶️ Speaking sentence {i}: {sentence}")
        speak_segment(sentence, lang=lang)

        # Add a short pause (you can tweak this)
        if i < len(sentences):
            time.sleep(0.7)

    print("\n✅ All sentences spoken.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        input_text = " ".join(sys.argv[1:])
    else:
        input_text = input("Enter text to speak: ")

    speak(input_text)
