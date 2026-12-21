import os
from dotenv import load_dotenv, find_dotenv
from openai import OpenAI

load_dotenv(find_dotenv())
key = os.getenv("GROQ_API_KEY")
print("Key found:", key is not None)

client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=key)
resp = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    max_tokens=50,
    messages=[{"role": "user", "content": "Say hello in 5 words."}],
)
print(resp.choices[0].message.content)