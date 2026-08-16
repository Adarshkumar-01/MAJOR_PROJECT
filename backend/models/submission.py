from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from ..database.db import Base


class Submission(Base):
    """
    Submission model representing user code submissions for concepts.
    Links users to concepts and stores execution results.
    """
    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    concept_id = Column(Integer, ForeignKey("concepts.id"), nullable=False, index=True)
    code_text = Column(Text, nullable=False)
    output = Column(Text, nullable=True)
    error_text = Column(Text, nullable=True)
    score = Column(Integer, nullable=True)
    execution_time = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    ai_review = Column(Text, nullable=True)

    analysis_json = Column(Text, nullable=True)

    optimization_json = Column(Text, nullable=True)

    plagiarism_json = Column(Text, nullable=True)

    hints_json = Column(Text, nullable=True)

    algorithm_detected = Column(Text, nullable=True)

    time_complexity = Column(Text, nullable=True)

    # Relationships
    user = relationship("User", backref="submissions")
    concept = relationship("Concept", back_populates="submissions")

    def __repr__(self):
        return f"<Submission(id={self.id}, user_id={self.user_id}, concept_id={self.concept_id}, score={self.score})>"
