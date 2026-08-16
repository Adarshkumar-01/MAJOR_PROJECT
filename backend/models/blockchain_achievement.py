from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from ..database.db import Base


class BlockchainAchievement(Base):
    """
    Tamper-proof record of a mastered concept.

    Only a SHA-256 hash of (user_id + concept_id + mastery + achievement_type
    + timestamp) is ever sent to the blockchain - no source code, personal
    info, submissions, or AI feedback are stored on-chain or in this table.
    """
    __tablename__ = "blockchain_achievements"
    __table_args__ = (
        UniqueConstraint(
            "user_id", "concept_id", "achievement_type",
            name="uq_user_concept_achievement"
        ),
    )

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    concept_id = Column(Integer, ForeignKey("concepts.id"), nullable=False, index=True)

    achievement_type = Column(String(100), nullable=False, default="Concept Mastered")
    mastery_score = Column(Integer, nullable=False)

    achievement_hash = Column(String(66), nullable=False)  # 0x + 64 hex chars

    tx_hash = Column(String(80), nullable=True)
    block_number = Column(Integer, nullable=True)

    # pending -> record created, chain call not yet confirmed
    # verified -> transaction mined successfully
    # failed   -> chain call errored (node down, no funds, etc.)
    status = Column(String(20), nullable=False, default="pending")

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", backref="blockchain_achievements")
    concept = relationship("Concept", backref="blockchain_achievements")

    def __repr__(self):
        return (
            f"<BlockchainAchievement(user_id={self.user_id}, "
            f"concept_id={self.concept_id}, status='{self.status}')>"
        )
