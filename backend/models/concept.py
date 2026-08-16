from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import relationship
from ..database.db import Base


class Concept(Base):
    """
    Concept model representing programming concepts/topics.
    Each concept can have multiple submissions and mastery levels.
    """
    __tablename__ = "concepts"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    language = Column(String(50), default="Java", nullable=False)
    topic = Column(String(255), nullable=False, index=True)
    explanation = Column(Text, nullable=False)
    detailed_explanation = Column(Text)

    syntax_explanation = Column(Text)

    theory_examples = Column(Text)

    key_points = Column(Text)

    common_mistakes = Column(Text)

    quiz_questions = Column(Text)

    example_code = Column(Text, nullable=False)
    difficulty = Column(String(50), nullable=False)  # Easy, Medium, Hard
    order_index = Column(Integer, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    submissions = relationship("Submission", back_populates="concept", cascade="all, delete-orphan")
    mastery_levels = relationship("Mastery", back_populates="concept", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Concept(id={self.id}, topic='{self.topic}', language='{self.language}', difficulty='{self.difficulty}')>"
