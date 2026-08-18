import sys
import io
import traceback
import threading

from security import is_really_safe


# =========================
# SAFE PYTHON RUNNER
# =========================

def run_python_code(code: str, timeout: int = 3) -> dict:
    """
    Safely executes Python code with timeout protection
    """

    # =========================
    # SECURITY CHECK
    # =========================
    if not is_really_safe(code):
        return {
            "status": "error",
            "output": "Unsafe code detected (execution blocked)"
        }

    output_buffer = io.StringIO()
    error_buffer = io.StringIO()

    # isolated execution environment
    exec_env = {}

    def target():
        try:
            sys.stdout = output_buffer
            sys.stderr = error_buffer

            exec(code, exec_env, exec_env)

        except Exception:
            error_buffer.write(traceback.format_exc())

        finally:
            sys.stdout = sys.__stdout__
            sys.stderr = sys.__stderr__

    thread = threading.Thread(target=target)
    thread.start()
    thread.join(timeout)

    # =========================
    # TIMEOUT CHECK
    # =========================
    if thread.is_alive():
        return {
            "status": "error",
            "output": "Execution Timeout: Code took too long to run"
        }

    output = output_buffer.getvalue().strip()
    error = error_buffer.getvalue().strip()

    if error:
        return {
            "status": "error",
            "output": error
        }

    return {
        "status": "success",
        "output": output if output else "Code executed successfully (no output)"
    }