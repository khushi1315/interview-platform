import re
from typing import Dict, Any
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def calculate_ats_score(text: str, skills: List[str]) -> int:
    """Calculate ATS score based on resume quality"""
    try:
        score = 0
        max_score = 100

        # 1. Keyword density (30 points)
        if len(skills) > 0:
            skill_density = len(skills) / (len(text.split()) if len(text.split()) > 0 else 1)
            # Ideal density is 5-10%
            if 0.05 <= skill_density <= 0.1:
                score += 30
            elif skill_density > 0.1:
                score += 20  # Penalize spamming
            else:
                score += 15  # Few skills

        # 2. Formatting quality (20 points)
        # Check for multiple sections (education, experience, skills, etc.)
        sections = ["experience", "education", "skills", "projects", "certifications", "summary", "objective"]
        section_count = 0
        text_lower = text.lower()

        for section in sections:
            pattern = r'\b' + re.escape(section) + r'\b'
            if re.search(pattern, text_lower):
                section_count += 1

        if section_count >= 4:
            score += 20
        elif section_count >= 2:
            score += 10

        # 3. Section completeness (25 points)
        # Check for key sections
        critical_sections = ["experience", "education", "skills"]
        completed_sections = 0

        for section in critical_sections:
            pattern = r'\b' + re.escape(section) + r'\b'
            if re.search(pattern, text_lower):
                completed_sections += 1

        score += completed_sections * 8

        # 4. Length appropriateness (15 points)
        word_count = len(text.split())
        if 400 <= word_count <= 800:
            score += 15
        elif word_count >= 801:
            score += 8  # Penalty for being too long
        elif word_count >= 200:
            score += 10  # Minimum length

        # 5. Contact information (10 points)
        contact_indicators = ["email", "phone", "linkedin", "github", "portfolio"]
        contact_count = 0
        for indicator in contact_indicators:
            pattern = r'\b' + re.escape(indicator) + r'\b'
            if re.search(pattern, text_lower):
                contact_count += 1

        score += contact_count * 3

        # Ensure score is between 0 and 100
        return max(0, min(100, score))
    except Exception as e:
        logger.error(f"Failed to calculate ATS score: {e}")
        return 0