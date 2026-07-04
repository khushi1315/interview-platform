from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.models.feedback import Feedback
from app.schemas.response import FeedbackResponse
from app.services.recommendation_service import RecommendationService
from app.services.interview_service import InterviewService
import uuid
import logging

router = APIRouter()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Get detailed feedback for interview
@router.get("/feedback/{interview_id}")
async def get_feedback(interview_id: str, db: AsyncSession = Depends(get_db)):
    # Get feedback record
    result = await db.execute(
        select(Feedback).where(Feedback.interview_id == uuid.UUID(interview_id))
    )
    feedback = result.scalar_one_or_none()

    if not feedback:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found"
        )

    # Get interview info
    interview_result = await db.execute(
        select(Interview).where(Interview.id == uuid.UUID(interview_id))
    )
    interview = interview_result.scalar_one_or_none()

    # Calculate overall metrics
    total_interviews = interview.user.total_interviews if interview.user else 0
    average_score = interview.user.average_score if interview.user else 0
    improvement = 0  # Calculate actual improvement
    rank = "Bronze"  # Calculate actual rank

    return FeedbackResponse(
        score=interview.total_score,
        total_interviews=total_interviews,
        improvement=improvement,
        rank=rank,
        strengths=feedback.strengths,
        weaknesses=feedback.weaknesses,
        improvement_tips=feedback.improvement_tips,
        recommended_roles=feedback.recommended_roles,
        learning_path=feedback.learning_path
    )

# Get summary feedback
@router.get("/feedback/summary")
async def get_feedback_summary():
    # Implementation pending
    return {
        "score": 75.5,
        "total_interviews": 5,
        "improvement": 10.2,
        "rank": "Silver",
        "strengths": ["Good technical knowledge", "Clear communication"],
        "weaknesses": ["Lacks leadership experience", "Needs better time management"],
    }

# Get role recommendations
@router.get("/recommendations")
async def get_recommendations():
    recommendation_service = RecommendationService()
    recommendations = await recommendation_service.get_role_recommendations()

    return recommendations