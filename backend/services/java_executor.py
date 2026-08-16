import subprocess
import os
import uuid
import time

TEMP_DIR = "temp_code"

if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)


def execute_java_code(code: str, input_data: str = None):

    unique_id = uuid.uuid4().hex
    file_name = f"Main_{unique_id}.java"
    class_name = f"Main_{unique_id}"

    file_path = os.path.join(TEMP_DIR, file_name)

    # Rename class name inside code
    code = code.replace("public class Main", f"public class {class_name}")

    with open(file_path, "w") as f:
        f.write(code)

    try:

        # -------------------------
        # Compile Step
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

        # ❗ Detect compilation error
        if compile_process.returncode != 0:

            return {
                "output": None,
                "error": compile_process.stderr.strip(),
                "execution_time_ms": 0,
                "compile_time_ms": compile_time
            }

        # -------------------------
        # Run Step
        # -------------------------
        run_start = time.perf_counter()

        run_process = subprocess.run(
            ["java", "-cp", TEMP_DIR, class_name],
            input=input_data,
            capture_output=True,
            text=True,
            timeout=10
        )

        run_end = time.perf_counter()
        execution_time = round((run_end - run_start) * 1000, 2)

        runtime_error = run_process.stderr.strip()

        # Ignore harmless JAVA_TOOL_OPTIONS warning
        if "Picked up JAVA_TOOL_OPTIONS" in runtime_error:
            runtime_error = ""

        return {
            "output": run_process.stdout.strip(),
            "error": runtime_error,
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