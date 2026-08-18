from ai.groq_service import debug_code as ai_debug_code


def debug_code(code, language):

    if not code.strip():
        return {
            "status": "error",
            "output": "Code is empty."
        }

    try:
        response = ai_debug_code(code,language)

        return {
            "status": "success",
            "output": response
        }

    except Exception as e:
        return {
            "status": "error",
            "output": str(e)
        }