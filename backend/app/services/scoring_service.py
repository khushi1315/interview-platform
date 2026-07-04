from typing import Dict, Any
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ScoringService:
    def __init__(self):
        pass

    def calculate_combined_score(self, nlp_score: float, confidence_score: float, communication_quality: float) -> float:
        """Calculate final interview score using formula"""
        # Final Score = 0.5 * NLPScore + 0.3 * ConfidenceScore + 0.2 * CommunicationQuality
        final_score = (
            0.5 * nlp_score +
            0.3 * confidence_score +
            0.2 * communication_quality
        )

        return round(final_score, 1)

    def calculate_question_score(self, answer_data: Dict[str, float]) -> float:
        """Calculate score for a single answer"""
        # Extract scores
        nlp_score = answer_data.get("nlp_score", 0)
        confidence_score = answer_data.get("confidence_score", 0)

        # Communication quality is average of clarity and grammar
        clarity_score = answer_data.get("clarity_score", 0)
        grammar_score = answer_data.get("grammar_score", 0)
        communication_quality = (clarity_score + grammar_score) / 2

        # Calculate combined score
        return self.calculate_combined_score(nlp_score, confidence_score, communication_quality)

    def calculate_total_score(self, interview_answers: list) -> float:
        """Calculate total interview score from all answers"""
        if not interview_answers:
            return 0.0

        # Calculate average of all question scores
        question_scores = [
            self.calculate_question_score(answer) for answer in interview_answers
        ]

        total_score = sum(question_scores) / len(question_scores)

        return round(total_score, 1)

    def get_score_breakdown(self, interview_answers: list) -> Dict[str, Any]:
        """Get detailed breakdown of scoring"""
        if not interview_answers:
            return {
                "nlp_scores": [],
                "confidence_scores": [],
                "communication_scores": [],
                "question_scores": [],
                "average_nlp": 0,
                "average_confidence": 0,
                "average_communication": 0,
                "total_score": 0
            }

        nlp_scores = [answer.get("nlp_score", 0) for answer in interview_answers]
        confidence_scores = [answer.get("confidence_score", 0) for answer in interview_answers]

        # Communication scores are average of clarity and grammar
        communication_scores = [
            (answer.get("clarity_score", 0) + answer.get("grammar_score", 0)) / 2
            for answer in interview_answers
        ]

        question_scores = [
            self.calculate_question_score(answer) for answer in interview_answers
        ]

        return {
            "nlp_scores": nlp_scores,
            "confidence_scores": confidence_scores,
            "communication_scores": communication_scores,
            "question_scores": question_scores,
            "average_nlp": round(sum(nlp_scores) / len(nlp_scores), 1),
            "average_confidence": round(sum(confidence_scores) / len(confidence_scores), 1),
            "average_communication": round(sum(communication_scores) / len(communication_scores), 1),
            "total_score": round(sum(question_scores) / len(question_scores), 1)
        }