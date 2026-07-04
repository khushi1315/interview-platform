from typing import List, Dict, Any
import json
import logging
from sentence_transformers import SentenceTransformer
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RecommendationService:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

        # Load role data
        # In production, this would come from a file or database
        self.roles_database = self._load_roles_database()
        self.skills_database = self._load_skills_database()

    def _load_roles_database(self) -> List[Dict[str, Any]]:
        """Load role database from file or return mock data"""
        return [
            {
                "role": "Software Engineer",
                "required_skills": [
                    "Python", "Java", "JavaScript", "SQL", "Git", "Docker",
                    "Linux", "REST APIs", "Data Structures", "Algorithms"
                ],
                "salary_range": "$80,000 - $120,000",
                "experience_level": "Entry to Mid-level"
            },
            {
                "role": "Data Scientist",
                "required_skills": [
                    "Python", "R", "SQL", "Machine Learning", "Statistics",
                    "TensorFlow", "Pandas", "NumPy", "Jupyter", "Data Visualization"
                ],
                "salary_range": "$90,000 - $140,000",
                "experience_level": "Mid-level"
            },
            {
                "role": "Product Manager",
                "required_skills": [
                    "Agile", "Scrum", "User Stories", "Roadmapping", "Market Research",
                    "Competitive Analysis", "Communication", "Leadership", "Stakeholder Management"
                ],
                "salary_range": "$95,000 - $150,000",
                "experience_level": "Mid to Senior"
            },
            {
                "role": "DevOps Engineer",
                "required_skills": [
                    "AWS", "Azure", "Docker", "Kubernetes", "CI/CD", "Terraform",
                    "Jenkins", "Linux", "Monitoring", "Logging"
                ],
                "salary_range": "$95,000 - $150,000",
                "experience_level": "Mid to Senior"
            }
        ]

    def _load_skills_database(self) -> Dict[str, List[str]]:
        """Load skills database from file or return mock data"""
        return {
            "Programming": ["Python", "Java", "JavaScript", "C++", "Go", "Ruby"],
            "Data Science": ["Machine Learning", "Statistics", "R", "TensorFlow", "Pandas", "NumPy"],
            "DevOps": ["Docker", "Kubernetes", "AWS", "Azure", "CI/CD", "Jenkins", "Terraform"],
            "Soft Skills": ["Communication", "Leadership", "Teamwork", "Problem Solving", "Time Management"],
            "Domain-specific": ["Healthcare", "Finance", "E-commerce", "Social Media"]
        }

    async def match_roles(self, skills: List[str]) -> List[Dict[str, Any]]:
        """Match user skills with job roles"""
        try:
            results = []

            for role in self.roles_database:
                required_skills = role["required_skills"]

                # Calculate match percentage based on skill overlap
                matching_skills = set(required_skills) & set(skills)
                match_percentage = len(matching_skills) / len(required_skills) * 100

                # Create skill gaps
                missing_skills = [skill for skill in required_skills if skill not in skills]

                results.append({
                    "role": role["role"],
                    "matchPercentage": round(match_percentage, 1),
                    "requiredSkills": required_skills,
                    "missingSkills": missing_skills,
                    "salaryRange": role["salary_range"],
                    "experienceLevel": role["experience_level"]
                })

            # Sort by match percentage
            results.sort(key=lambda x: x["matchPercentage"], reverse=True)

            return results[:3]  # Return top 3 matches
        except Exception as e:
            logger.error(f"Failed to match roles: {e}")
            return []

    async def analyze_skill_gaps(self, user_skills: List[str], target_role: str) -> Dict[str, Any]:
        """Analyze skill gaps between current skills and target role"""
        try:
            # Find target role
            target = next((r for r in self.roles_database if r["role"] == target_role), None)

            if not target:
                return {"missingSkills": [], "prioritySkills": [], "learningPath": []}

            required_skills = set(target["required_skills"])
            user_skills_set = set(user_skills)

            # Calculate missing skills
            missing_skills = list(required_skills - user_skills_set)

            # Calculate priority skills (those that are important in the role and lacking)
            priority_skills = missing_skills[:3]  # Just take top 3, in real implementation would weight by role importance

            # Generate learning path
            learning_path = []
            for skill in missing_skills:
                learning_path.append({
                    "skill": skill,
                    "recommended_resources": [
                        f"Learn {skill} on Coursera",
                        f"Build a project using {skill}",
                        f"Practice {skill} on Leetcode"
                    ],
                    "estimated_time": "4-8 weeks",
                    "difficulty": "Medium"
                })

            return {
                "missingSkills": missing_skills,
                "prioritySkills": priority_skills,
                "learningPath": learning_path
            }
        except Exception as e:
            logger.error(f"Failed to analyze skill gaps: {e}")
            return {"missingSkills": [], "prioritySkills": [], "learningPath": []}

    async def generate_learning_path(self, missing_skills: List[str]) -> List[Dict[str, Any]]:
        """Generate step-by-step learning path for missing skills"""
        try:
            learning_path = []

            for skill in missing_skills:
                # Find appropriate learning resources
                resources = [
                    f"Beginner course on {skill} from Coursera",
                    f"Medium article explaining {skill}",
                    f"Build a small project using {skill}",
                    f"Practice {skill} on HackerRank"
                ]

                learning_path.append({
                    "skill": skill,
                    "recommended_resources": resources,
                    "estimated_time": "4 weeks",
                    "difficulty": "Medium",
                    "priority": "Medium"
                })

            return learning_path
        except Exception as e:
            logger.error(f"Failed to generate learning path: {e}")
            return []

    async def get_role_recommendations(self) -> List[Dict[str, Any]]:
        """Get role recommendations based on user's profile"""
        # In a real implementation, this would analyze user's resume, interviews, etc.
        # For now, return mock data
        return [
            {
                "role": "Software Engineer",
                "matchPercentage": 85,
                "requiredSkills": [
                    "Python", "Java", "JavaScript", "SQL", "Git", "Docker",
                    "Linux", "REST APIs", "Data Structures", "Algorithms"
                ],
                "missingSkills": [
                    "Kubernetes", "AWS", "CI/CD", "Docker Compose"
                ],
                "salaryRange": "$80,000 - $120,000"
            },
            {
                "role": "Data Scientist",
                "matchPercentage": 65,
                "requiredSkills": [
                    "Python", "R", "SQL", "Machine Learning", "Statistics",
                    "TensorFlow", "Pandas", "NumPy", "Jupyter", "Data Visualization"
                ],
                "missingSkills": [
                    "Statistics", "TensorFlow", "Data Visualization", "Scikit-learn"
                ],
                "salaryRange": "$90,000 - $140,000"
            }
        ]