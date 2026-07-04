from sqlalchemy import Column, String, Text, DateTime, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship  
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid

class Interview(Base):
    __tablename__ = "interviews"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    role = Column(String)
    difficulty = Column(String)
    status = Column(String)  # 'in_progress', 'completed', 'abandoned'
    total_score = Column(Float)
    questions_asked = Column(Integer)
    start_time = Column(DateTime(timezone=True))
    end_time = Column(DateTime(timezone=True))
    duration = Column(Integer)  # in seconds

    # Relationships
    user = relationship("User", back_populates="interviews")
    answers = relationship("Answer", back_populates="interview")
    feedback = relationship("Feedback", back_populates="interview", uselist=False)

    def __repr__(self):
        return f"<Interview(id={self.id}, role={self.role})>"
