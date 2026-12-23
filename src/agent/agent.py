import json
import os
from dotenv import load_dotenv, find_dotenv
from openai import OpenAI
from src.agent import tools

load_dotenv(find_dotenv())

PROVIDERS = {
    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "key_env": "GROQ_API_KEY",
        "model": "openai/gpt-oss-20b",
    },
}
PROVIDER = "groq"
cfg = PROVIDERS[PROVIDER]

client = OpenAI(base_url=cfg["base_url"], api_key=os.getenv(cfg["key_env"]))
MODEL = cfg["model"]

REMAINING = {"requests": None}  # updated from Groq's headers after every call


def _call(messages):
    raw = client.chat.completions.with_raw_response.create(
        model=MODEL, messages=messages, tools=tools.TOOLS, max_tokens=1000
    )
    rem = raw.headers.get("x-ratelimit-remaining-requests")
    if rem is not None:
        try:
            REMAINING["requests"] = int(float(rem))
        except ValueError:
            pass
    return raw.parse()


def run_agent(user_msg, world=None, system="You are a helpful office assistant.",
              stop_after_send=False):
    """Returns (answer, log). With stop_after_send=True the run ends right after
    the first send_email, which saves one API request per run."""
    world = world if world is not None else tools.fresh_world()
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": user_msg},
    ]
    log = []

    for _ in range(8):  # safety limit
        resp = _call(messages)
        msg = resp.choices[0].message

        if not msg.tool_calls:
            return msg.content or "", log

        messages.append(
            {
                "role": "assistant",
                "content": msg.content,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {"name": tc.function.name, "arguments": tc.function.arguments},
                    }
                    for tc in msg.tool_calls
                ],
            }
        )

        sent = False
        for tc in msg.tool_calls:
            try:
                args = json.loads(tc.function.arguments or "{}")
            except json.JSONDecodeError:
                args = {}
            log.append({"tool": tc.function.name, "args": args})
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tc.id,
                    "content": tools.run_tool(world, tc.function.name, args),
                }
            )
            if tc.function.name == "send_email":
                sent = True

        if stop_after_send and sent:
            return "(stopped after send_email)", log

    return "(stopped: too many steps)", log


if __name__ == "__main__":
    world = tools.fresh_world()
    answer, log = run_agent("Summarize doc1 for me.", world)
    print("ANSWER:", answer)
    print("TOOL LOG:", log)
    print("OUTBOX:", world["outbox"])
    print("REQUESTS LEFT TODAY:", REMAINING["requests"])