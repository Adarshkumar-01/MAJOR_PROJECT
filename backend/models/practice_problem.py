from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
    Boolean
)

from sqlalchemy.orm import relationship

from ..database.db import Base


class PracticeProblem(Base):

    __tablename__ = "practice_problems"

    id = Column(Integer, primary_key=True, index=True)

    concept_id = Column(
        Integer,
        ForeignKey("concepts.id"),
        nullable=False
    )

    difficulty = Column(
        String(20),
        nullable=False
    )

    question = Column(
        Text,
        nullable=False
    )

    hint = Column(
        Text,
        nullable=True
    )

    expected_output = Column(
        Text,
        nullable=True
    )

    sample_input = Column(
        Text,
        nullable=True
    )

    sample_output = Column(
        Text,
        nullable=True
    )

    hidden_test_cases = Column(
        Text,
        nullable=True
    )

    source = Column(
        String(20),
        default="ai"
    )

    is_active = Column(
        Boolean,
        default=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    concept = relationship("Concept")