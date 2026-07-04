from sentence_transformers import SentenceTransformer
import numpy as np
import logging
from typing import List, Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize model
model = SentenceTransformer('all-MiniLM-L6-v2')

class RoleMatcher:
    def __init__(self):
        # Load roles database
        # In production, this would come from a file or database
        self.roles_database = [
            {
                "role": "Software Engineer",
                "required_skills": [
                    "Python", "Java", "JavaScript", "SQL", "Git", "Docker",
                    "Linux", "REST APIs", "Data Structures", "Algorithms"
                ],
                "description": "Software engineer requires strong programming skills and system design knowledge"
            },
            {
                "role": "Data Scientist",
                "required_skills": [
                    "Python", "R", "SQL", "Machine Learning", "Statistics",
                    "TensorFlow", "Pandas", "NumPy", "Jupyter", "Data Visualization"
                ],
                "description": "Data scientist needs strong statistical skills and machine learning expertise"
            },
            {
                "role": "Product Manager",
                "required_skills": [
                    "Agile", "Scrum", "User Stories", "Roadmapping", "Market Research",
                    "Competitive Analysis", "Communication", "Leadership", "Stakeholder Management"
                ],
                "description": "Product manager needs communication and leadership skills to guide product development"
            }
        ]

        # Generate embeddings for roles
        self.role_embeddings = []
        for role in self.roles_database:
            # Create embedding from role description and skills
            text = f"{role['role']} {role['description']} {' '.join(role['required_skills'])}"
            embedding = model.encode([text])[0]
            self.role_embeddings.append(embedding)

    def match_roles(self, user_skills: List[str]) -> List[Dict[str, Any]]:
        """Match user skills with job roles"""
        try:
            # Create user profile embedding
            user_profile_text = " ".join(user_skills)
            user_embedding = model.encode([user_profile_text])[0]

            # Calculate similarities
            similarities = []
            for i, role_embedding in enumerate(self.role_embeddings):
                similarity = np.dot(user_embedding, role_embedding) / (
                    np.linalg.norm(user_embedding) * np.linalg.norm(role_embedding)
                )
                similarities.append((i, similarity))

            # Sort by similarity
            similarities.sort(key=lambda x: x[1], reverse=True)

            # Return top 3 matches
            results = []
            for i, similarity in similarities[:3]:
                role = self.roles_database[i]
                results.append({
                    "role": role["role"],
                    "matchPercentage": round(similarity * 100, 1),
                    "requiredSkills": role["required_skills"],
                    "description": role["description"]
                })

            return results
        except Exception as e:
            logger.error(f"Failed to match roles: {e}")
            return []