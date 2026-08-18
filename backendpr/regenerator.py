from ai.groq_service import regenerate_code as ai_regenerate_code


def regenerate_code(code, language):

    if not code.strip():
        return {
            "status": "error",
            "output": "Code is empty."
        }

    try:
        response = ai_regenerate_code(code,language)

        return {
            "status": "success",
            "output": response
        }

    except Exception as e:
        return {
            "status": "error",
            "output": str(e)
        }