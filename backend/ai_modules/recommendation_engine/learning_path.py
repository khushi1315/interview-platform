from typing import List, Dict, Any
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LearningPath:
    def __init__(self):
        # Define learning resources
        self.resources = {
            "Python": [
                "Python for Everybody - Coursera",
                "Automate the Boring Stuff with Python",
                "Real Python Tutorials"
            ],
            "JavaScript": [
                "JavaScript Algorithms and Data Structures - FreeCodeCamp",
                "Eloquent JavaScript - Book",
                "The Modern JavaScript Tutorial - Online"
            ],
            "SQL": [
                "SQLZoo - Online Tutorial",
                "Khan Academy SQL",
                "PostgreSQL Tutorial - YouTube"
            ],
            "Machine Learning": [
                "Andrew Ng Machine Learning - Coursera",
                "Hands-On Machine Learning - Book",
                "Kaggle Micro-Courses"
            ],
            "Docker": [
                "Docker Documentation",
                "Docker for Beginners - YouTube",
                "Docker in Practice - Book"
            ],
            "AWS": [
                "AWS Certified Solutions Architect - Training",
                "AWS Documentation",
                "A Cloud Guru Courses"
            ],
            "Communication": [
                "Crucial Conversations - Book",
                "How to Win Friends and Influence People - Book",
                "Toastmasters International"
            ],
            "Leadership": [
                "The Five Dysfunctions of a Team - Book",
                "Leaders Eat Last - Book",
                "Harvard Business School Leadership Programs"
            ]
        }

    def generate_learning_path(self, missing_skills: List[str]) -> List[Dict[str, Any]]:
        """Generate step-by-step learning path for missing skills"""
        try:
            learning_path = []

            for skill in missing_skills:
                # Find appropriate learning resources
                resources = self.resources.get(skill, [])

                # Determine difficulty and estimated time
                if skill in ["Python", "JavaScript", "SQL"]:
                    difficulty = "Beginner"
                    estimated_time = "4-8 weeks"
                elif skill in ["Machine Learning", "Docker", "AWS"]:
                    difficulty = "Intermediate"
                    estimated_time = "8-16 weeks"
                elif skill in ["Communication", "Leadership"]:
                    difficulty = "Beginner"
                    estimated_time = "4-8 weeks"
                else:
                    difficulty = "Intermediate"
                    estimated_time = "8-12 weeks"

                learning_path.append({
                    "skill": skill,
                    "recommended_resources": resources,
                    "estimated_time": estimated_time,
                    "difficulty": difficulty
                })

            return learning_path
        except Exception as e:
            logger.error(f"Failed to generate learning path: {e}")
            return []