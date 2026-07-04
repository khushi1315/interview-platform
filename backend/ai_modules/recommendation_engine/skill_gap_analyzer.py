from typing import List, Dict, Any
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SkillGapAnalyzer:
    def __init__(self):
        # Load skills database
        # In production, this would come from a file or database
        self.skills_database = {
            "Programming": ["Python", "Java", "JavaScript", "C++", "Go", "Ruby"],
            "Data Science": ["Machine Learning", "Statistics", "R", "TensorFlow", "Pandas", "NumPy"],
            "DevOps": ["Docker", "Kubernetes", "AWS", "Azure", "CI/CD", "Jenkins", "Terraform"],
            "Soft Skills": ["Communication", "Leadership", "Teamwork", "Problem Solving", "Time Management"],
            "Domain-specific": ["Healthcare", "Finance", "E-commerce", "Social Media"]
        }

        # Define role requirements
        self.role_requirements = {
            "Software Engineer": {
                "required_skills": [
                    "Python", "Java", "JavaScript", "SQL", "Git", "Docker",
                    "Linux", "REST APIs", "Data Structures", "Algorithms"
                ]
            },
            "Data Scientist": {
                "required_skills": [
                    "Python", "R", "SQL", "Machine Learning", "Statistics",
                    "TensorFlow", "Pandas", "NumPy", "Jupyter", "Data Visualization"
                ]
            }
        }

    def analyze_skill_gaps(self, current_skills: List[str], target_role: str) -> Dict[str, Any]:
        """Analyze skill gaps between current skills and target role requirements"""
        try:
            # Get target role requirements
            target_skills = self.role_requirements.get(target_role, {}).get("required_skills", [])

            # Calculate missing skills
            current_skills_set = set(current_skills)
            target_skills_set = set(target_skills)
            missing_skills = list(target_skills_set - current_skills_set)

            # Calculate skill overlap
            matching_skills = list(current_skills_set & target_skills_set)

            # Calculate priority of missing skills
            # Higher priority for skills that are critical and commonly required
            priority_skills = missing_skills[:3]  # Just take top 3 for now

            return {
                "currentSkills": current_skills,
                "missingSkills": missing_skills,
                "matchingSkills": matching_skills,
                "prioritySkills": priority_skills,
                "skill_overlap_percentage": round(len(matching_skills) / len(target_skills) * 100, 1)
            }
        except Exception as e:
            logger.error(f"Failed to analyze skill gaps: {e}")
            return {"currentSkills": [], "missingSkills": [], "matchingSkills": [], "prioritySkills": [], "skill_overlap_percentage": 0}