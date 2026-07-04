import re
from typing import List, Dict
import json
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load skills database
with open("../../../../datasets/skills_database.json", "r") as f:
    skills_database = json.load(f)

# Create mapping from skills to categories
skill_to_category = {}
for category, skills in skills_database.items():
    for skill in skills:
        skill_to_category[skill.lower()] = category

# Create synonyms mapping
synonyms = {
    "js": "javascript",
    "node": "node.js",
    "node.js": "node.js",
    "reactjs": "react",
    "react.js": "react",
    "angularjs": "angular",
    "angular.js": "angular",
    "vuejs": "vue",
    "vue.js": "vue",
    "aws": "amazon web services",
    "azure": "microsoft azure",
    "gcp": "google cloud platform",
    "ci/cd": "continuous integration and continuous deployment",
    "devops": "software development and operations",
    "sql": "structured query language",
    "nosql": "non-sql database",
    "graphql": "graph query language"
}

def extract_skills(text: str) -> List[str]:
    """Extract skills from resume text using keyword matching"""
    try:
        text_lower = text.lower()
        found_skills = set()

        # Check for exact matches
        for skill, category in skill_to_category.items():
            # Use word boundaries to match whole words
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text_lower):
                found_skills.add(skill)

        # Check for synonyms
        for synonym, canonical in synonyms.items():
            pattern = r'\b' + re.escape(synonym) + r'\b'
            if re.search(pattern, text_lower):
                found_skills.add(canonical)

        # Return unique skills
        return list(found_skills)
    except Exception as e:
        logger.error(f"Failed to extract skills: {e}")
        return []