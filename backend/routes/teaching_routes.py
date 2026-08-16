from fastapi import APIRouter

from ..services.concept_teaching_service import generate_concept_explanation
from ..services.example_generator_service import generate_examples
from ..services.quiz_generator_service import generate_quiz

router = APIRouter()


@router.get("/concept/explain/{concept}")
def explain_concept(concept: str, level: str = "beginner"):

    explanation = generate_concept_explanation(concept, level)

    return {
        "concept": concept,
        "level": level,
        "teaching_content": explanation
    }

@router.get("/concept/examples/{concept}")
def get_examples(concept: str):

    examples = generate_examples(concept)

    return {
        "concept": concept,
        "examples": examples
    }
@router.get("/concept/quiz/{concept}")
def get_quiz(concept: str):

    quiz = generate_quiz(concept)

    return {
        "concept": concept,
        "quiz": quiz
    }