from sentence_transformers import SentenceTransformer
import numpy as np
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize model
model = SentenceTransformer('all-MiniLM-L6-v2')

def calculate_semantic_similarity(answer: str, expected_answer: str) -> float:
    """Calculate semantic similarity between candidate answer and expected answer"""
    try:
        # Encode both answers
        embeddings = model.encode([answer, expected_answer])

        # Calculate cosine similarity
        similarity = np.dot(embeddings[0], embeddings[1]) / (
            np.linalg.norm(embeddings[0]) * np.linalg.norm(embeddings[1])
        )

        # Convert to percentage 0-100
        return int(similarity * 100)
    except Exception as e:
        logger.error(f"Failed to calculate semantic similarity: {e}")
        return 0