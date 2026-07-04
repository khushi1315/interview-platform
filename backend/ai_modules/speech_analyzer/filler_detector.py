import re
import logging
from typing import Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class FillerDetector:
    def __init__(self):
        # Common filler words
        self.fillers = [
            "um", "uh", "like", "basically", "actually", "you know", "so", "right?",
            "kinda", "sorta", "alright", "anyway", "and then", "you see", "well",
            "i mean", "just", "actually", "perhaps", "maybe", "probably", "certainly",
            "definitely", "obviously", "clearly", "literally", "totally"
        ]

    def detect_fillers(self, text: str) -> Dict[str, int]:
        """Detect filler words in text"""
        try:
            # Convert to lowercase for matching
            text_lower = text.lower()

            # Count occurrences of each filler
            counts = {}
            for filler in self.fillers:
                # Use word boundaries to match whole words
                pattern = r'\b' + re.escape(filler) + r'\b'
                matches = re.findall(pattern, text_lower)
                counts[filler] = len(matches)

            return counts
        except Exception as e:
            logger.error(f"Failed to detect fillers: {e}")
            return {}

    def calculate_filler_frequency(self, text: str) -> float:
        """Calculate frequency of filler words"""
        try:
            filler_counts = self.detect_fillers(text)
            total_fillers = sum(filler_counts.values())

            word_count = len(text.split())
            if word_count == 0:
                return 0.0

            # Calculate percentage of words that are fillers
            filler_frequency = (total_fillers / word_count) * 100

            return round(filler_frequency, 1)
        except Exception as e:
            logger.error(f"Failed to calculate filler frequency: {e}")
            return 0.0