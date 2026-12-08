import os

from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if api_key is None:
    raise SystemExit("GEMINI_API_KEY nahi mili. .env check karo.")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="ajh ki ai news search krke batao kia kia new model aya he",
)

print(response.text)