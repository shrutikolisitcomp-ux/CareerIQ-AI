import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
FALLBACK_MODELS = ["gemini-3.5-flash-lite"]

def ask_gemini(prompt: str) -> str:
    models = [MODEL] + [m for m in FALLBACK_MODELS if m != MODEL]
    last_error = ""
    for model in models:
        for attempt in range(3):
            try:
                response = _client.models.generate_content(model=model, contents=prompt)
                return response.text
            except Exception as e:
                last_error = str(e)
                busy = "503" in last_error or "429" in last_error or "UNAVAILABLE" in last_error
                if busy:
                    time.sleep(2 * (attempt + 1))  # wait 2s, 4s, 6s then retry
                    continue
                break  # other errors (wrong model, bad key): try next model
    return f"AI error: {last_error}"