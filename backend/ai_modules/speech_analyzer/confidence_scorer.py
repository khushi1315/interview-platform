import logging
from typing import Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ConfidenceScorer:
    def __init__(self):
        pass

    def calculate_confidence(self, speaking_rate: float, pause_control: float, filler_reduction: float, energy_stability: float) -> Dict[str, Any]:
        """Calculate confidence score using formula"""
        try:
            # Confidence = 0.3*SpeechRate + 0.3*PauseControl + 0.2*FillerReduction + 0.2*EnergyStability
            # Scale each feature to 0-100
            rate_score = min(100, max(0, (speaking_rate - 100) * 1.5 + 50))
            pause_score = max(0, 100 - (pause_control * 20))  # penalize long pauses
            filler_score = min(100, max(0, filler_reduction))
            energy_score = min(100, max(0, energy_stability * 50 + 50))  # higher variance = more energy

            confidence_score = (
                0.3 * rate_score +
                0.3 * pause_score +
                0.2 * filler_score +
                0.2 * energy_score
            )

            # Determine confidence level
            if confidence_score >= 80:
                level = "High"
            elif confidence_score >= 60:
                level = "Medium"
            else:
                level = "Low"

            return {
                "confidence_score": round(max(0, min(100, confidence_score)), 1),
                "confidence_level": level,
                "sub_scores": {
                    "speech_rate": rate_score,
                    "pause_control": pause_score,
                    "filler_reduction": filler_score,
                    "energy_stability": energy_score
                }
            }
        except Exception as e:
            logger.error(f"Failed to calculate confidence: {e}")
            return {
                "confidence_score": 0,
                "confidence_level": "Low",
                "sub_scores": {
                    "speech_rate": 0,
                    "pause_control": 0,
                    "filler_reduction": 0,
                    "energy_stability": 0
                }
            }