import librosa
import numpy as np
import logging
import os
from typing import Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SpeechService:
    def __init__(self):
        # Initialize STT engine
        pass

    async def transcribe_audio(self, audio_url: str) -> str:
        """Transcribe audio using Whisper"""
        # In a real implementation, this would use OpenAI's Whisper
        # For now, return placeholder
        return "Transcribed text from audio"

    async def extract_features(self, audio_path: str) -> Dict[str, Any]:
        """Extract speech features using librosa"""
        try:
            # Load audio file
            y, sr = librosa.load(audio_path)

            # Calculate speaking rate (words per minute)
            # This is a placeholder - would need text transcription for accurate calculation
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

    async def detect_fillers(self, text: str) -> Dict[str, int]:
        """Detect filler words using regex"""
        try:
            fillers = [
                "um", "uh", "like", "basically", "actually", "you know", "so", "right?", "kinda", "sorta"
            ]

            # Count fillers using regex with word boundaries
            counts = {}
            for filler in fillers:
                pattern = r'\b' + re.escape(filler) + r'\b'
                matches = re.findall(pattern, text.lower())
                counts[filler] = len(matches)

            return counts
        except Exception as e:
            logger.error(f"Failed to detect fillers: {e}")
            return {"um": 0, "uh": 0, "like": 0, "basically": 0, "actually": 0, "you know": 0, "so": 0}

    async def calculate_confidence(self, speaking_rate: float, pause_duration: float, filler_reduction: float, energy_stability: float) -> float:
        """Calculate confidence score using formula"""
        # Confidence = 0.3*SpeechRate + 0.3*PauseControl + 0.2*FillerReduction + 0.2*EnergyStability
        # Scale each feature to 0-100
        rate_score = min(100, max(0, (speaking_rate - 100) * 1.5 + 50))
        pause_score = max(0, 100 - (pause_duration * 20))  # penalize long pauses
        filler_score = min(100, max(0, filler_reduction))
        energy_score = min(100, max(0, energy_stability * 50 + 50))  # higher variance = more energy

        confidence_score = (
            0.3 * rate_score +
            0.3 * pause_score +
            0.2 * filler_score +
            0.2 * energy_score
        )

        return round(confidence_score, 1)

    async def get_speech_metrics(self, audio_url: str) -> Dict[str, Any]:
        """Get complete speech analysis metrics"""
        try:
            # Transcribe audio
            text = await self.transcribe_audio(audio_url)

            # Extract features
            features = await self.extract_features(audio_url)

            # Detect fillers
            fillers = await self.detect_fillers(text)

            # Calculate filler reduction
            total_fillers = sum(fillers.values())
            filler_reduction = max(0, 100 - (total_fillers * 5))

            # Calculate confidence
            confidence = await self.calculate_confidence(
                features["speaking_rate"],
                features["pause_duration"],
                filler_reduction,
                features["energy_variance"]
            )

            # Determine confidence level
            if confidence >= 80:
                level = "High"
            elif confidence >= 60:
                level = "Medium"
            else:
                level = "Low"

            return {
                "transcription": text,
                "speaking_rate": features["speaking_rate"],
                "pause_duration": features["pause_duration"],
                "filler_words": fillers,
                "filler_reduction": filler_reduction,
                "energy_variance": features["energy_variance"],
                "pitch_variation": features["pitch_variation"],
                "confidence_score": confidence,
                "confidence_level": level
            }
        except Exception as e:
            logger.error(f"Failed to get speech metrics: {e}")
            return {
                "transcription": "",
                "speaking_rate": 0,
                "pause_duration": 0,
                "filler_words": {},
                "filler_reduction": 0,
                "energy_variance": 0,
                "pitch_variation": 0,
                "confidence_score": 0,
                "confidence_level": "Low"
            }