import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ClientError

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if api_key is None:
    raise SystemExit("GEMINI_API_KEY nahi mili. .env check karo.")

client = genai.Client(api_key=api_key)
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

try:
    response = client.models.generate_content(
        model=model,
        contents="Aaj ki AI news search karke batao kaunse naye models aaye hain.",
        config=types.GenerateContentConfig(
            tools=[types.Tool(google_search=types.GoogleSearch())]
        ),
    )
except ClientError as error:
    if error.code == 429:
        raise SystemExit(
            "Gemini API quota khatam ho gayi hai (429). "
            "   oogle AI Studio mein billing/plan aur rate-limit usage check karo."
        ) from error
    raise SystemExit(f"Gemini API error ({error.code}): {error.message}") from error

print(response.text)