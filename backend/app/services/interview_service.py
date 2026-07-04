from typing import List, Dict, Any
import json
from datetime import datetime
from app.ai_modules.interview_questions import interview_questions
from app.services.nlp_service import NLPService
from app.services.speech_service import SpeechService
from app.services.scoring_service import ScoringService
from app.services.recommendation_service import RecommendationService
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class InterviewService:
    def __init__(self):
        self.nlp_service = NLPService()
        self.speech_service = SpeechService()
        self.scoring_service = ScoringService()
        self.recommendation_service = RecommendationService()

    async def generate_questions(self, role: str, difficulty: str, num_questions: int) -> List[str]:
        """Generate interview questions based on role and difficulty"""
        try:
            # Get questions matching role and difficulty
            questions = []

            # Filter questions by role and difficulty
            for category, category_questions in interview_questions.items():
                for q in category_questions:
                    if q["role"] == role and q["difficulty"] == difficulty:
                        questions.append(q["question"])
                        if len(questions) >= num_questions:
                            break
                if len(questions) >= num_questions:
                    break

            # If we don't have enough questions, add some general ones
            if len(questions) < num_questions:
                for category, category_questions in interview_questions.items():
                    for q in category_questions:
                        if len(questions) >= num_questions:
                            break
                        if q["question"] not in questions:
                            questions.append(q["question"])

            # Return first num_questions questions
            return questions[:num_questions]
        except Exception as e:
            logger.error(f"Failed to generate questions: {e}")
            return ["What is your background?"] * num_questions

    async def evaluate_answer(self, answer_text: str, audio_url: str, expected_answer: str) -> Dict[str, float]:
        """Evaluate a candidate answer"""
        try:
            # Calculate NLP scores from text
            semantic_score = await self.nlp_service.calculate_semantic_similarity(
                answer_text, expected_answer
            )
            grammar_score = await self.nlp_service.check_grammar(answer_text)
            clarity_score = await self.nlp_service.calculate_clarity(answer_text)
            technical_score = await self.nlp_service.measure_technical_depth(answer_text)
            nlp_score = self.nlp_service.get_nlp_score(
                semantic_score, grammar_score, clarity_score, technical_score
            )

            # Calculate confidence score from speech
            confidence_score = 0.0
            if audio_url:
                speech_metrics = await self.speech_service.get_speech_metrics(audio_url)
                confidence_score = speech_metrics.get("confidence_score", 0.0)

            return {
                "semantic_score": semantic_score,
                "grammar_score": grammar_score,
                "clarity_score": clarity_score,
                "technical_score": technical_score,
                "nlp_score": nlp_score,
                "confidence_score": confidence_score
            }
        except Exception as e:
            logger.error(f"Failed to evaluate answer: {e}")
            return {
                "semantic_score": 0.0,
                "grammar_score": 0.0,
                "clarity_score": 0.0,
                "technical_score": 0.0,
                "nlp_score": 0.0,
                "confidence_score": 0.0
            }

    async def calculate_score(self, answer_data: Dict[str, float]) -> float:
        """Calculate overall question score"""
        try:
            # Use the defined formula: 0.5*NLP + 0.3*Confidence + 0.2*Communication
            nlp_score = answer_data.get("nlp_score", 0)
            confidence_score = answer_data.get("confidence_score", 0)
            communication_score = (answer_data.get("clarity_score", 0) +
                                 answer_data.get("grammar_score", 0)) / 2

            final_score = (0.5 * nlp_score + 0.3 * confidence_score + 0.2 * communication_score)

            return round(final_score, 1)
        except Exception as e:
            logger.error(f"Failed to calculate score: {e}")
            return 0.0

    async def calculate_total_score(self, interview_id: str) -> float:
        """Calculate total interview score"""
        # Implementation pending
        return 75.0

    async def generate_feedback(self, interview_id: str) -> Dict[str, Any]:
        """Generate comprehensive feedback for an interview"""
        try:
            # Get all answers for this interview
            # This would be implemented with database queries

            # Calculate strengths and weaknesses
            strengths = ["Good technical knowledge", "Clear communication"]
            weaknesses = ["Needs to improve time management", "Lacks leadership examples"]

            # Generate improvement tips
            improvement_tips = [
                {"tip": "Practice answering behavioral questions with STAR method", "priority": "high", "time": "2 weeks"},
                {"tip": "Improve your public speaking skills", "priority": "medium", "time": "4 weeks"}
            ]

            # Get role recommendations
            recommended_roles = await self.recommendation_service.get_role_recommendations()

            # Generate learning path
            learning_path = []

            return {
                "strengths": strengths,
                "weaknesses": weaknesses,
                "improvement_tips": improvement_tips,
                "recommended_roles": recommended_roles,
                "learning_path": learning_path
            }
        except Exception as e:
            logger.error(f"Failed to generate feedback: {e}")
            return {
                "strengths": [],
                "weaknesses": [],
                "improvement_tips": [],
                "recommended_roles": [],
                "learning_path": []
            }