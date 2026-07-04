from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.models.interview import Interview
from app.models.answer import Answer
from app.schemas.request import InterviewStartRequest, AnswerSubmitRequest
from app.schemas.response import InterviewResponse
from app.services.interview_service import InterviewService
from app.ai_modules.interview_questions import interview_questions
import uuid
import logging

router = APIRouter()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Start interview
@router.post("/start-interview", response_model=InterviewResponse)
async def start_interview(
    request: InterviewStartRequest,
    db: AsyncSession = Depends(get_db)
):
    interview_service = InterviewService()

    # Generate interview questions
    questions = await interview_service.generate_questions(
        request.role,
        request.difficulty,
        request.num_questions
    )

    # Create interview record
    interview = Interview(
        role=request.role,
        difficulty=request.difficulty,
        status="in_progress",
        questions_asked=request.num_questions,
        start_time=datetime.utcnow()
    )
    db.add(interview)
    await db.commit()
    await db.refresh(interview)

    # Return first question
    return InterviewResponse(
        interview_id=str(interview.id),
        question=questions[0],
        question_number=1,
        progress=0,
        total_questions=request.num_questions
    )

# Submit answer
@router.post("/submit-answer", response_model=InterviewResponse)
async def submit_answer(
    request: AnswerSubmitRequest,
    db: AsyncSession = Depends(get_db)
):
    # Get interview
    interview_result = await db.execute(
        select(Interview).where(Interview.id == uuid.UUID(request.interview_id))
    )
    interview = interview_result.scalar_one_or_none()

    if not interview:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Interview not found"
        )

    # Process answer (text or audio)
    interview_service = InterviewService()

    # Get expected answer for this question number
    # In a real implementation, this would come from the interview questions database
    expected_answer = "Expected answer placeholder"  # Replace with actual expected answer

    # Analyze answer
    analysis = await interview_service.evaluate_answer(
        request.answer_text,
        request.audio_url,
        expected_answer
    )

    # Save answer to database
    answer = Answer(
        interview_id=interview.id,
        question=request.question_number,
        user_answer_text=request.answer_text,
        user_answer_audio_url=request.audio_url,
        expected_answer=expected_answer,
        semantic_score=analysis["semantic_score"],
        grammar_score=analysis["grammar_score"],
        clarity_score=analysis["clarity_score"],
        technical_score=analysis["technical_score"],
        nlp_score=analysis["nlp_score"],
        confidence_score=analysis["confidence_score"]
    )
    db.add(answer)
    await db.commit()
    await db.refresh(answer)

    # Get next question
    next_question_num = request.question_number + 1
    if next_question_num <= interview.questions_asked:
        # In a real implementation, get the next question from the question bank
        next_question = f"Next question {next_question_num}"
    else:
        next_question = None

    return InterviewResponse(
        interview_id=str(interview.id),
        question=next_question,
        question_number=next_question_num,
        progress=next_question_num - 1,
        total_questions=interview.questions_asked
    )

# Get next question
@router.get("/next-question/{interview_id}")
async def get_next_question(interview_id: str, db: AsyncSession = Depends(get_db)):
    # Implementation pending
    return {"question": "Placeholder question"}

# End interview
@router.post("/end-interview/{interview_id}")
async def end_interview(interview_id: str, db: AsyncSession = Depends(get_db)):
    # Get interview
    interview_result = await db.execute(
        select(Interview).where(Interview.id == uuid.UUID(interview_id))
    )
    interview = interview_result.scalar_one_or_none()

    if not interview:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Interview not found"
        )

    # Calculate final score
    interview_service = InterviewService()
    final_score = await interview_service.calculate_total_score(interview_id)

    # Generate feedback
    feedback = await interview_service.generate_feedback(interview_id)

    # Update interview
    interview.total_score = final_score
    interview.status = "completed"
    interview.end_time = datetime.utcnow()
    interview.duration = (interview.end_time - interview.start_time).total_seconds()

    await db.commit()
    return {"total_score": final_score, "feedback_id": feedback.id}

# Get interview details
@router.get("/interview/{interview_id}")
async def get_interview(interview_id: str, db: AsyncSession = Depends(get_db)):
    # Implementation pending
    return {"interview": "placeholder"}