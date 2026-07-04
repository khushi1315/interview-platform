import re
import logging
from typing import Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def measure_technical_depth(text: str) -> float:
    """Measure technical depth of answer"""
    try:
        # Keywords for different technical domains
        technical_keywords = {
            'programming': ['algorithm', 'data structure', 'time complexity', 'space complexity', 'recursion', 'dynamic programming', 'object-oriented', 'functional programming'],
            'system design': ['scalability', 'load balancing', 'caching', 'database sharding', 'microservices', 'api design', 'consistency', 'latency', 'throughput'],
            'machine learning': ['model', 'training', 'validation', 'accuracy', 'precision', 'recall', 'bias', 'overfitting', 'feature engineering', 'hyperparameter', 'cross-validation', 'neural network', 'tensorflow', 'pytorch'],
            'devops': ['docker', 'kubernetes', 'ci/cd', 'jenkins', 'github actions', 'azure pipelines', 'monitoring', 'logging', 'infrastructure as code', 'terraform', 'ansible', 'puppet'],
            'database': ['sql', 'nosql', 'relational database', 'indexing', 'transactions', 'normalization', 'denormalization', 'joins', 'optimization'],
            'cloud': ['aws', 'azure', 'gcp', 'ec2', 's3', 'lambda', 'rds', 'cloudfront', 'iam', 'vpc']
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
        if key_counts >= 8:
            depth_score = min(100, depth_score + 20)
        elif key_counts >= 5:
            depth_score = min(100, depth_score + 10)

        return round(depth_score, 1)
    except Exception as e:
        logger.error(f"Failed to measure technical depth: {e}")
        return 0