from typing import List, Dict, Any
import json
from app.ai_modules.resume_analyzer.extractor import extract_text_from_pdf
from app.ai_modules.resume_analyzer.skill_matcher import extract_skills
from app.ai_modules.resume_analyzer.ats_scorer import calculate_ats_score
from app.ai_modules.resume_analyzer.role_recommender import recommend_roles
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ResumeService:
    async def parse_pdf(self, pdf_content: bytes) -> str:
        """Extract text from PDF using pdfplumber"""
        try:
            text = extract_text_from_pdf(pdf_content)
            logger.info("Successfully extracted text from PDF")
            return text
        except Exception as e:
            logger.error(f"Failed to extract text from PDF: {e}")
            raise Exception("Could not extract text from PDF")

    async def analyze_resume(self, pdf_content: bytes) -> Dict[str, Any]:
        """Full resume analysis pipeline"""
        try:
            # Extract text
            extracted_text = await self.parse_pdf(pdf_content)

            # Extract skills
            found_skills = extract_skills(extracted_text)

            # Calculate ATS score
            ats_score = calculate_ats_score(extracted_text, found_skills)

            # Find missing skills
            missing_skills = await self.find_missing_skills(found_skills)

            # Recommend roles
            recommended_roles = recommend_roles(extracted_text)

            # Generate skill gaps
            skill_gaps = self.generate_skill_gaps(found_skills, missing_skills)

            parsed_at = datetime.utcnow()

            return {
                "extracted_text": extracted_text,
                "ats_score": ats_score,
                "missing_skills": missing_skills,
                "recommended_roles": recommended_roles,
                "skill_gaps": skill_gaps,
                "parsed_at": parsed_at
            }
        except Exception as e:
            logger.error(f"Failed to analyze resume: {e}")
            raise Exception("Resume analysis failed")

    async def find_missing_skills(self, found_skills: List[str]) -> List[Dict[str, str]]:
        """Find skills that are missing from the resume"""
        # This would compare against industry standard skills
        # For now, return placeholder
        return [
            {"name": "TensorFlow", "category": "Programming", "priority": "high"},
            {"name": "Docker", "category": "DevOps", "priority": "medium"},
        ]

    def generate_skill_gaps(self, found_skills: List[str], missing_skills: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """Generate visual skill gap representation"""
        # Implementation pending
        return []

    def save_analysis(self, user_id: str, analysis: Dict[str, Any]) -> str:
        """Save analysis to database"""
        # Implementation pending
        return "resume_id"