from pydantic import BaseModel, Field
from typing import List, Optional

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    user: dict

class ResumeAnalysisResponse(BaseModel):
    ats_score: int
    missing_skills: List[dict]
    recommended_roles: List[dict]
    skill_gaps: List[dict]

class InterviewResponse(BaseModel):
    interview_id: str
    question: str
    question_number: int
    progress: int
    total_questions: int

class FeedbackResponse(BaseModel):
    score: float
    total_interviews: int
    improvement: float
    rank: str
    strengths: List[str]
    weaknesses: List[str]
    improvement_tips: List[dict]
    recommended_roles: List[dict]
    learning_path: List[dict]