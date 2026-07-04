from sqlalchemy import Column, DateTime, ForeignKey
from sqlalchemy.orm import relationship  
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid

class Feedback(Base):
    __tablename__ = "feedback"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    interview_id = Column(UUID(as_uuid=True), ForeignKey("interviews.id"))
    strengths = Column(JSONB)
    weaknesses = Column(JSONB)
    improvement_tips = Column(JSONB)
    recommended_roles = Column(JSONB)
    learning_path = Column(JSONB)
    generated_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    interview = relationship("Interview", back_populates="feedback")

    def __repr__(self):
        return f"<Feedback(id={self.id}, interview_id={self.interview_id})>"
