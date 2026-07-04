import whisper
import logging
import os
from typing import Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class STTEngine:
    def __init__(self):
        # Load model (small is fast, large is accurate)
        # In production, use a model optimized for your use case
        try:
            # Load small model for faster processing
            self.model = whisper.load_model("small")
            logger.info("Whisper model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load Whisper model: {e}")
            raise Exception("Could not load speech recognition model")

    def transcribe_audio(self, audio_file_path: str) -> str:
        """Transcribe audio file using Whisper"""
        try:
            # Check if file exists
            if not os.path.exists(audio_file_path):
                raise FileNotFoundError(f"Audio file not found: {audio_file_path}")

            # Transcribe audio
            result = self.model.transcribe(audio_file_path)

            # Return transcribed text
            return result["text"].strip()
        except Exception as e:
            logger.error(f"Failed to transcribe audio: {e}")
            raise Exception("Could not transcribe audio")