from sqlalchemy import Column, Text, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship  
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid

class Answer(Base):
    __tablename__ = "answers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    interview_id = Column(UUID(as_uuid=True), ForeignKey("interviews.id"))
    question = Column(Text)
    question_number = Column(Integer)
    user_answer_text = Column(Text)
    user_answer_audio_url = Column(String)
    expected_answer = Column(Text)
    semantic_score = Column(Float)
    grammar_score = Column(Float)
    clarity_score = Column(Float)
    technical_score = Column(Float)
    nlp_score = Column(Float)
    confidence_score = Column(Float)
    speech_metrics = Column(JSONB)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    interview = relationship("Interview", back_populates="answers")

    def __repr__(self):
        return f"<Answer(id={self.id}, interview_id={self.interview_id})>"
