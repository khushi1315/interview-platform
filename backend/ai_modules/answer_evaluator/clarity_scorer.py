from readability import Readability
import re
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def calculate_clarity(text: str) -> float:
    """Calculate clarity score using readability metrics"""
    try:
        # Calculate Flesch-Kincaid readability score
        r = Readability(text)
        fk = r.flesch_kincaid()

        # Convert to 0-100 scale
        # Flesch-Kincaid scores range from 0-100
        # 90-100: Very Easy, 80-89: Easy, 70-79: Fairly Easy, etc.
        # We'll normalize this to a 0-100 scale
        clarity_score = min(100, max(0, fk.score))

        # Adjust for average sentence length
        sentences = text.count('.') + text.count('!') + text.count('?')
        if sentences > 0:
            avg_sentence_length = len(text.split()) / sentences
            # Penalize very long sentences
            if avg_sentence_length > 20:
                clarity_score *= (20 / avg_sentence_length)

        # Adjust for vocabulary diversity
        words = text.split()
        unique_words = len(set(words))
        if len(words) > 0:
            diversity_score = min(100, unique_words / len(words) * 100)
            # Weight diversity score
            clarity_score = (clarity_score + diversity_score) / 2

        # Adjust for conciseness
        # Remove extra whitespace and count characters
        clean_text = re.sub(r'\s+', ' ', text).strip()
        char_count = len(clean_text)
        word_count = len(words)

        if word_count > 0:
            chars_per_word = char_count / word_count
            # Ideal is ~5 chars per word
            if chars_per_word > 7:
                # Too many long words
                clarity_score *= 0.85

        return round(clarity_score, 1)
    except Exception as e:
        logger.error(f"Failed to calculate clarity: {e}")
        return 0