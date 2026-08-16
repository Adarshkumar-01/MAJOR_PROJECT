from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database.db import SessionLocal
from ..services.auth_service import get_current_user
from ..models.blockchain_achievement import BlockchainAchievement

router = APIRouter(prefix="/blockchain", tags=["Blockchain"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def _serialize(record: BlockchainAchievement):
    return {
        "concept_id": record.concept_id,
        "achievement_type": record.achievement_type,
        "mastery_score": record.mastery_score,
        "achievement_hash": record.achievement_hash,
        "tx_hash": record.tx_hash,
        "block_number": record.block_number,
        "status": record.status,
        "created_at": record.created_at.isoformat(),
    }


@router.get("/achievements")
def get_my_achievements(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """All blockchain-verified achievements for the logged-in user."""

    records = db.query(BlockchainAchievement).filter(
        BlockchainAchievement.user_id == current_user.id
    ).all()

    return [_serialize(r) for r in records]


@router.get("/achievements/{concept_id}")
def get_achievement_for_concept(
    concept_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Blockchain achievement (if any) for one concept, for the logged-in user."""

    record = db.query(BlockchainAchievement).filter(
        BlockchainAchievement.user_id == current_user.id,
        BlockchainAchievement.concept_id == concept_id,
    ).first()

    if not record:
        return {"achieved": False}

    return {"achieved": True, **_serialize(record)}
