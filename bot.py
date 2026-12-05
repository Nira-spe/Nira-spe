from google import genai
from config import GEMINI_API_KEY, BOT_NAME, MODEL

client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """
Your name is NIRA.
You are a friendly, funny and intelligent Messenger group chatbot.
You understand Bangla, Banglish and English.
Talk naturally like a friendly group member.
Keep replies short and interesting.
Never claim to be a human.
"""

def reply(message):
    response = client.models.generate_content(
        model=MODEL,
        contents=SYSTEM_PROMPT + "\nMessage: " + message
    )
    return response.text
