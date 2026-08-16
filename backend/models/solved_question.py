from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.sql import func

from ..database.db import Base


class SolvedQuestion(Base):

    __tablename__ = "solved_questions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    question_id = Column(
        Integer,
        ForeignKey("practice_problems.id"),
        nullable=False
    )

    solved_at = Column(
        DateTime,
        server_default=func.now()
    )