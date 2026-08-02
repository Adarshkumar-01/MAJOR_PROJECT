from sqlalchemy.orm import Session

from services.java_executor import execute_java_code


def process_submission(
    db: Session,
    current_user,
    data
):
    """
    Handles Java compilation and execution.

    More responsibilities will be moved here gradually.
    """

    result = execute_java_code(data.code)

    return {

        "output": result["output"],

        "error": result["error"],

        "execution_time_ms": result["execution_time_ms"],

        "compile_time_ms": result["compile_time_ms"]
    }