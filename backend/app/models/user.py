from sqlalchemy import Column, String, Text, DateTime, Integer, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship 
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base
import uuid

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, index=True)
    name = Column(String)
    password_hash = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    total_interviews = Column(Integer, default=0)
    average_score = Column(Float, default=0.0)

    # Relationships
    resumes = relationship("Resume", back_populates="user")
    interviews = relationship("Interview", back_populates="user")

    def __repr__(self):
        return f"<User(id={self.id}, email={self.email})>"
