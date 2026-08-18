import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")
client = Groq(api_key=API_KEY)
try:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": "Explain what an AI code debugger does in two sentences."
            }
        ]
    )

    print(response.choices[0].message.content)

except Exception as e:
    print("Error:", e)