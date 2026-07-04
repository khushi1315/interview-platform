from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class SignupRequest(BaseModel):
    email: EmailStr
    password: str
    name: str

class ResumeUploadRequest(BaseModel):
    file_url: str  # This will be the public URL from Supabase storage

class InterviewStartRequest(BaseModel):
    role: str = Field(..., description="Job role for the interview")
    difficulty: str = Field(..., description="Difficulty level: easy, medium, hard")
    num_questions: int = Field(..., ge=3, le=10, description="Number of questions (3-10)")

class AnswerSubmitRequest(BaseModel):
    interview_id: str
    answer_text: Optional[str] = None
    audio_url: Optional[str] = None
    question_number: int

class AnalyzeAnswerRequest(BaseModel):
    user_answer: str
    expected_answer: str

class AnalyzeSpeechRequest(BaseModel):
    audio_url: str