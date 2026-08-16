import hashlib
from datetime import datetime, timezone

from ..models.blockchain_achievement import BlockchainAchievement
from ..services.blockchain_service import record_achievement_on_chain


def build_achievement_hash(user_id, concept_id, mastery_score, achievement_type, timestamp):
    """
    Deterministic SHA-256 hash of the achievement data.
    If any of these fields change later, the hash won't match -
    that mismatch is the actual tamper-proof verification mechanism.
    """
    raw = f"{user_id}{concept_id}{mastery_score}{achievement_type}{timestamp}"
    return "0x" + hashlib.sha256(raw.encode("utf-8")).hexdigest()


def create_concept_mastered_achievement(db, user_id, concept_id, mastery_score):
    """
    Call this only when a concept has just become mastered
    (mastery_score >= 70 AND easy/medium/hard all solved) - never on
    every correct submission, that would spam the chain with transactions.

    Idempotent: if this user already has a "Concept Mastered" achievement
    for this concept, it's returned as-is and nothing new is recorded.
    """

    existing = db.query(BlockchainAchievement).filter(
        BlockchainAchievement.user_id == user_id,
        BlockchainAchievement.concept_id == concept_id,
        BlockchainAchievement.achievement_type == "Concept Mastered",
    ).first()

    if existing:
        return existing

    timestamp = int(datetime.now(timezone.utc).timestamp())

    achievement_hash = build_achievement_hash(
        user_id=user_id,
        concept_id=concept_id,
        mastery_score=mastery_score,
        achievement_type="Concept Mastered",
        timestamp=timestamp,
    )

    record = BlockchainAchievement(
        user_id=user_id,
        concept_id=concept_id,
        achievement_type="Concept Mastered",
        mastery_score=mastery_score,
        achievement_hash=achievement_hash,
        status="pending",
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    try:

        chain_result = record_achievement_on_chain(achievement_hash)

        record.tx_hash = chain_result["tx_hash"]
        record.block_number = chain_result["block_number"]
        record.status = "verified"

    except Exception as e:

        # Don't let a down blockchain node fail the student's submission -
        # the achievement stays "pending"/"failed" and can be retried later.
        record.status = "failed"
        print(f"[blockchain] failed to record achievement: {e}")

    db.commit()
    db.refresh(record)

    return record
