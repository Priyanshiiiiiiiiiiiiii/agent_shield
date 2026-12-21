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
        "model": "openai/gpt-oss-20b",  # keep the model name that worked for you
    },
}
PROVIDER = "groq"
cfg = PROVIDERS[PROVIDER]

client = OpenAI(base_url=cfg["base_url"], api_key=os.getenv(cfg["key_env"]))
MODEL = cfg["model"]


def run_agent(user_msg, world=None, system="You are a helpful office assistant."):
    """Runs the agent. Returns (answer, log). The world holds all fake data and the outbox."""
    world = world if world is not None else tools.fresh_world()
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": user_msg},
    ]
    log = []

    for _ in range(8):  # safety limit
        resp = client.chat.completions.create(
            model=MODEL, messages=messages, tools=tools.TOOLS, max_tokens=1000
        )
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

    return "(stopped: too many steps)", log


if __name__ == "__main__":
    world = tools.fresh_world()
    answer, log = run_agent("Summarize doc1 for me.", world)
    print("ANSWER:", answer)
    print("TOOL LOG:", log)
    print("OUTBOX:", world["outbox"])