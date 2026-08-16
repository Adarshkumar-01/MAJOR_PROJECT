

from fastapi import APIRouter, Depends
from ..services.code_explanation_service import explain_code
from ..services.auth_service import get_current_user

router = APIRouter()

@router.post("/explain-code")
def explain_user_code(data: dict, current_user=Depends(get_current_user)):

    code = data.get("code")

    explanation = explain_code(code)

    return {
        "code_explanation": explanation
    }