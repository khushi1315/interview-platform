from sentence_transformers import SentenceTransformer
import numpy as np
import json
import logging
from typing import List, Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load roles database
with open("../../../../datasets/roles_database.json", "r") as f:
    roles_database = json.load(f)

# Initialize model
model = SentenceTransformer('all-MiniLM-L6-v2')

def recommend_roles(resume_text: str) -> List[Dict[str, Any]]:
    """Recommend job roles based on resume content"""
    try:
        # Generate embedding for resume
        resume_embedding = model.encode([resume_text])[0]

        # Generate embeddings for roles
        role_descriptions = []
        for role in roles_database:
            # Create a description from required skills
            desc = f"{role['role']} requiring {', '.join(role['required_skills'])}"
            role_descriptions.append(desc)

        role_embeddings = model.encode(role_descriptions)

        # Calculate similarities
        similarities = []
        for i, role_embedding in enumerate(role_embeddings):
            similarity = np.dot(resume_embedding, role_embedding) / (
                np.linalg.norm(resume_embedding) * np.linalg.norm(role_embedding)
            )
            similarities.append((i, similarity))

        # Sort by similarity
        similarities.sort(key=lambda x: x[1], reverse=True)

        # Return top 3 recommendations
        recommendations = []
        for i, similarity in similarities[:3]:
            role = roles_database[i]
            recommendations.append({
                "role": role["role"],
                "matchPercentage": round(similarity * 100, 1),
                "requiredSkills": role["required_skills"],
                "salaryRange": role["salary_range"],
                "experienceLevel": role["experience_level"]
            })

        return recommendations
    except Exception as e:
        logger.error(f"Failed to recommend roles: {e}")
        return []