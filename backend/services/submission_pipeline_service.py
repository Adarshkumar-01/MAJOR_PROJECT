from sqlalchemy.orm import Session

from ..services.java_executor import execute_java_code


def process_submission(
    db: Session,
    current_user,
    data
):
    """
    Handles Java compilation and execution.

    More responsibilities will be moved here gradually.
    """

    # Attempt to locate sample input for the question so the program receives stdin
    sample_input = None
    try:
        from ..models.practice_problem import PracticeProblem

        problem = None
        if hasattr(data, "question_id"):
            problem = db.query(PracticeProblem).filter(PracticeProblem.id == data.question_id).first()

        if problem and problem.sample_input:
            sample_input = problem.sample_input
    except Exception:
        sample_input = None

    result = execute_java_code(data.code, input_data=sample_input)

    return {

        "output": result["output"],

        "error": result["error"],

        "execution_time_ms": result["execution_time_ms"],

        "compile_time_ms": result["compile_time_ms"]
    }