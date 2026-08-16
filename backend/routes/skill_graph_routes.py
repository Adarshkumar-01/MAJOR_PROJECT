from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database.db import SessionLocal
from ..services.auth_service import get_current_user
from ..services.skill_graph_service import generate_skill_graph

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/skill-graph")
def get_skill_graph(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    graph = generate_skill_graph(
        db,
        current_user.id
    )

    return {
        "skill_graph": graph
    }