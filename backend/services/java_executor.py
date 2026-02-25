import subprocess
import os
import uuid
import time

TEMP_DIR = "temp_code"

if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)


def execute_java_code(code: str):

    unique_id = uuid.uuid4().hex
    file_name = f"Main_{unique_id}.java"
    class_name = f"Main_{unique_id}"

    file_path = os.path.join(TEMP_DIR, file_name)

    with open(file_path, "w") as f:
        f.write(code.replace("Main", class_name))

    try:
        # -------------------------
        # 1️⃣ Compile Step
        # -------------------------
        compile_start = time.perf_counter()

        compile_process = subprocess.run(
            ["javac", file_path],
            capture_output=True,
            text=True,
            timeout=5
        )

        compile_end = time.perf_counter()
        compile_time = round((compile_end - compile_start) * 1000, 2)

        if compile_process.returncode != 0:

            raw_compile_error = compile_process.stderr
            clean_compile_error = ""

            # Ignore harmless JAVA_TOOL_OPTIONS message
            if raw_compile_error and not raw_compile_error.startswith("Picked up JAVA_TOOL_OPTIONS"):
                clean_compile_error = raw_compile_error

            return {
                "output": None,
                "error": clean_compile_error,
                "execution_time_ms": 0,
                "compile_time_ms": compile_time
            }

        # -------------------------
        # 2️⃣ Execution Step
        # -------------------------
        run_start = time.perf_counter()

        run_process = subprocess.run(
            ["java", "-cp", TEMP_DIR, class_name],
            capture_output=True,
            text=True,
            timeout=5
        )

        run_end = time.perf_counter()
        execution_time = round((run_end - run_start) * 1000, 2)

        raw_error = run_process.stderr if run_process.stderr else ""
        clean_error = ""

        # Ignore harmless JAVA_TOOL_OPTIONS message
        if raw_error and not raw_error.startswith("Picked up JAVA_TOOL_OPTIONS"):
            clean_error = raw_error

        return {
            "output": run_process.stdout,
            "error": clean_error,
            "execution_time_ms": execution_time,
            "compile_time_ms": compile_time
        }

    except subprocess.TimeoutExpired:
        return {
            "output": None,
            "error": "Execution timed out.",
            "execution_time_ms": 5000,
            "compile_time_ms": 0
        }

    except Exception as e:
        return {
            "output": None,
            "error": str(e),
            "execution_time_ms": 0,
            "compile_time_ms": 0
        }