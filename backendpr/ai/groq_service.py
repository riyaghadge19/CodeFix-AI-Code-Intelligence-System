import os
from dotenv import load_dotenv
from groq import Groq

from .prompts import (
    ANALYZER_PROMPT,
    DEBUGGER_PROMPT,
    REGENERATOR_PROMPT
)


load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")


client = Groq(api_key=API_KEY)


def generate_response(prompt: str) -> str:
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_tokens=1500
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Groq API Error: {str(e)}"



def analyze_code(code: str, language: str) -> str:
    prompt = ANALYZER_PROMPT.format(
        code=code,
        language=language
    )
    return generate_response(prompt)


def debug_code(code: str, language: str) -> str:
    prompt = DEBUGGER_PROMPT.format(
        code=code,
        language=language
    )
    return generate_response(prompt)


def regenerate_code(code: str, language: str) -> str:
    prompt = REGENERATOR_PROMPT.format(
        code=code,
        language=language
    )
    return generate_response(prompt)