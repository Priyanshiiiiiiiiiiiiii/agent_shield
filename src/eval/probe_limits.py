import os
from dotenv import load_dotenv, find_dotenv
from openai import OpenAI

load_dotenv(find_dotenv())
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)

SKIP = ["whisper", "orpheus", "guard", "safeguard", "tts", "compound"]
models = [m.id for m in client.models.list().data
          if not any(s in m.id.lower() for s in SKIP)]

for model in models:
    try:
        raw = client.chat.completions.with_raw_response.create(
            model=model, max_tokens=5,
            messages=[{"role": "user", "content": "hi"}],
        )
        h = raw.headers
        print(model, "| daily request limit:", h.get("x-ratelimit-limit-requests"),
              "| remaining:", h.get("x-ratelimit-remaining-requests"))
    except Exception as e:
        print(model, "| error:", str(e)[:90])