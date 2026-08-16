from sqlalchemy import Column, Integer, ForeignKey
from ..database.db import Base


class ProblemProgress(Base):
    __tablename__ = "problem_progress"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    concept_id = Column(Integer, ForeignKey("concepts.id"))

    easy_solved = Column(Integer, default=0)
    medium_solved = Column(Integer, default=0)
    hard_solved = Column(Integer, default=0)

    total_attempts = Column(Integer, default=0)