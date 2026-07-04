import re
from typing import Dict, Any
import logging
from sentence_transformers import SentenceTransformer
from languagetool_python.language_check import LanguageTool
from readability import Readability
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class NLPService:
    def __init__(self):
        # Initialize models
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.tool = LanguageTool('en-US')

    async def calculate_semantic_similarity(self, answer: str, expected_answer: str) -> float:
        """Calculate semantic similarity between answers using Sentence-BERT"""
        try:
            # Encode sentences
            embeddings = self.model.encode([answer, expected_answer])

            # Calculate cosine similarity
            similarity = np.dot(embeddings[0], embeddings[1]) / (
                np.linalg.norm(embeddings[0]) * np.linalg.norm(embeddings[1])
            )

            # Convert to percentage 0-100
            return round(similarity * 100, 1)
        except Exception as e:
            logger.error(f"Failed to calculate semantic similarity: {e}")
            return 0.0

    async def check_grammar(self, text: str) -> float:
        """Check grammar and spelling errors"""
        try:
            matches = self.tool.check(text)

            # Calculate grammar score based on errors
            # More errors = lower score
            total_words = len(text.split())
            if total_words == 0:
                return 100.0

            # Convert errors to percentage
            error_rate = len(matches) / total_words
            grammar_score = max(0, 100 - (error_rate * 100 * 10))  # Scale factor

            return round(max(0, grammar_score), 1)
        except Exception as e:
            logger.error(f"Failed to check grammar: {e}")
            return 0.0

    async def calculate_clarity(self, text: str) -> float:
        """Calculate clarity score using readability metrics"""
        try:
            # Calculate Flesch-Kincaid readability score
            r = Readability(text)
            fk = r.flesch_kincaid()

            # Convert to 0-100 scale
            # Flesch-Kincaid scores range from 0-100
            # 90-100: Very Easy, 80-89: Easy, 70-79: Fairly Easy, etc.
            # We'll normalize this to a 0-100 scale
            clarity_score = min(100, max(0, fk.score))

            # Adjust for average sentence length
            sentences = text.count('.') + text.count('!') + text.count('?')
            if sentences > 0:
                avg_sentence_length = len(text.split()) / sentences
                # Penalize very long sentences
                if avg_sentence_length > 20:
                    clarity_score *= (20 / avg_sentence_length)

            return round(clarity_score, 1)
        except Exception as e:
            logger.error(f"Failed to calculate clarity: {e}")
            return 0.0

    async def measure_technical_depth(self, text: str) -> float:
        """Measure technical depth of answer"""
        try:
            # Keywords for different technical domains
            technical_keywords = {
                'programming': ['algorithm', 'data structure', 'time complexity', 'space complexity', 'recursion', 'dynamic programming', 'object-oriented', 'functional programming'],
                'system design': ['scalability', 'load balancing', 'caching', 'database sharding', 'microservices', 'API design', 'consistency'],
                'machine learning': ['model', 'training', 'validation', 'accuracy', 'precision', 'recall', 'bias', 'overfitting', 'feature engineering'],
                'devops': ['docker', 'kubernetes', 'ci/cd', 'jenkins', 'github actions', 'azure pipelines', 'monitoring', 'logging']
            }

            # Count keywords
            word_count = len(text.split())
            if word_count == 0:
                return 0.0

            key_counts = 0
            for domain, keywords in technical_keywords.items():
                for keyword in keywords:
                    if keyword in text.lower():
                        key_counts += 1

            # Calculate depth score
            depth_score = min(100, (key_counts / sum(len(kw) for kw in technical_keywords.values())) * 100)

            # Bonus for technical depth
            if key_counts >= 5:
                depth_score = min(100, depth_score + 15)
            elif key_counts >= 3:
                depth_score = min(100, depth_score + 8)

            return round(depth_score, 1)
        except Exception as e:
            logger.error(f"Failed to measure technical depth: {e}")
            return 0.0

    def get_nlp_score(self, semantic_score: float, grammar_score: float, clarity_score: float, technical_score: float) -> float:
        """Calculate weighted NLP score"""
        # Formula: 0.4 * SemanticSimilarity + 0.2 * GrammarScore + 0.2 * ClarityScore + 0.2 * TechnicalDepth
        nlp_score = (
            0.4 * semantic_score +
            0.2 * grammar_score +
            0.2 * clarity_score +
            0.2 * technical_score
        )

        return round(nlp_score, 1)