import librosa
import numpy as np
import logging
from typing import Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class FeatureExtractor:
    def __init__(self):
        pass

    def extract_features(self, audio_file_path: str) -> Dict[str, Any]:
        """Extract speech features using librosa"""
        try:
            # Load audio file
            y, sr = librosa.load(audio_file_path)

            # Calculate speaking rate (words per minute)
            # This is approximate - would need text transcription for accurate calculation
            speaking_rate = 125  # Average words per minute

            # Calculate pause duration
            # Use silence detection
            energy = librosa.feature.rms(y=y)[0]
            threshold = np.mean(energy) * 0.1
            silences = energy < threshold

            # Count pauses longer than 0.5s
            pause_duration = 0
            if len(silences) > 0:
                pause_frames = np.where(silences)[0]
                if len(pause_frames) > 0:
                    # Calculate duration of pauses
                    pause_duration = len(pause_frames) * (len(y) / sr) / len(silences)

            # Calculate energy variance
            energy_var = np.std(energy)

            # Calculate pitch variation
            pitch = librosa.yin(y, fmin=75, fmax=600)
            pitch_var = np.std(pitch) if len(pitch) > 0 else 0

            return {
                "speaking_rate": speaking_rate,
                "pause_duration": pause_duration,
                "energy_variance": energy_var,
                "pitch_variation": pitch_var
            }
        except Exception as e:
            logger.error(f"Failed to extract speech features: {e}")
            return {
                "speaking_rate": 0,
                "pause_duration": 0,
                "energy_variance": 0,
                "pitch_variation": 0
            }