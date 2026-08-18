from ai.groq_service import analyze_code as ai_analyze_code


def analyze_code(code, language):

    if not code.strip():
        return {
            "status": "error",
            "output": "Code is empty."
        }

    try:
        response = ai_analyze_code(code,language)

        return {
            "status": "success",
            "output": response
        }

    except Exception as e:
        return {
            "status": "error",
            "output": str(e)
        }