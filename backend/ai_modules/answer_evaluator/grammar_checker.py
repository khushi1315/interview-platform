from languagetool_python.language_check import LanguageTool
import re
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def check_grammar(text: str) -> float:
    """Check grammar and spelling errors"""
    try:
        # Initialize LanguageTool
        tool = LanguageTool('en-US')

        # Check text
        matches = tool.check(text)

        # Calculate grammar score
        # More errors = lower score
        total_words = len(text.split())
        if total_words == 0:
            return 100.0

        # Convert errors to percentage
        error_rate = len(matches) / total_words
        grammar_score = max(0, 100 - (error_rate * 100 * 10))  # Scale factor

        return max(0, grammar_score)
    except Exception as e:
        logger.error(f"Failed to check grammar: {e}")
        return 0