from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from ..database.db import Base


class Mastery(Base):
    """
    Mastery model tracking user mastery levels for each concept.
    Stores mastery score and attempt count for personalized learning paths.
    """
    __tablename__ = "mastery"
    __table_args__ = (
        UniqueConstraint("user_id", "concept_id", name="uq_user_concept"),
    )

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    concept_id = Column(Integer, ForeignKey("concepts.id"), nullable=False, index=True)
    mastery_score = Column(Integer, default=0, nullable=False)
    attempts = Column(Integer, default=0, nullable=False)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", backref="mastery_levels")
    concept = relationship("Concept", back_populates="mastery_levels")

    def __repr__(self):
        return f"<Mastery(id={self.id}, user_id={self.user_id}, concept_id={self.concept_id}, score={self.mastery_score}, attempts={self.attempts})>"
