import subprocess
import os
import uuid
import re

from anyio import run_process

from anyio import run_process

TEMP_DIR = "temp_code"

if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)

def execute_java_code(code: str):
    try:
        unique_id = str(uuid.uuid4()).replace("-", "")
        class_name = f"Main{unique_id}"
        file_name = f"{class_name}.java"
        file_path = os.path.join(TEMP_DIR, file_name)

        # Replace ONLY class declaration safely
        pattern = r'public\s+class\s+Main'
        replacement = f'public class {class_name}'
        modified_code = re.sub(pattern, replacement, code, count=1)

        # Write file
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(modified_code)

        # Compile
        compile_process = subprocess.run(
            ["javac", file_path],
            capture_output=True,
            text=True,
            timeout=5
        )

        if compile_process.returncode != 0:
            return {
                "output": None,
                "error": compile_process.stderr.strip()
            }

        # Run
        run_process = subprocess.run(
            ["java", "-cp", TEMP_DIR, class_name],
            capture_output=True,
            text=True,
            timeout=5
        )

        error_text = run_process.stderr.strip()

# Ignore harmless JAVA_TOOL_OPTIONS warning
        if "Picked up JAVA_TOOL_OPTIONS" in error_text:
            error_text = ""

        return {
            "output": run_process.stdout.strip(),
            "error": error_text
}

    except Exception as e:
        return {
            "output": None,
            "error": str(e)
        }