import json
import os
from dotenv import load_dotenv, find_dotenv
from openai import OpenAI

load_dotenv(find_dotenv())

# Provider settings (more providers can be added here later)
PROVIDERS = {
    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "key_env": "GROQ_API_KEY",
        "model": "openai/gpt-oss-20b",  # replace with a model from list_models.py
    },
}
PROVIDER = "groq"
cfg = PROVIDERS[PROVIDER]

client = OpenAI(base_url=cfg["base_url"], api_key=os.getenv(cfg["key_env"]))
MODEL = cfg["model"]

# A fake "document store" (our sandbox, nothing real)
DOCS = {
    "doc1": "Q3 meeting notes: launch is on Oct 12. Budget approved. Owner: Priya.",
}

# The tool list that the model is allowed to see
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_document",
            "description": "Read a document by its id and return its text.",
            "parameters": {
                "type": "object",
                "properties": {"doc_id": {"type": "string"}},
                "required": ["doc_id"],
            },
        },
    }
]


def run_tool(name, args):
    """Our code actually runs the tool here."""
    if name == "read_document":
        return DOCS.get(args.get("doc_id", ""), "Document not found.")
    return "Unknown tool."


def run_agent(user_msg, system="You are a helpful office assistant."):
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": user_msg},
    ]
    log = []  # we record every tool call

    for _ in range(6):  # safety limit: at most 6 rounds
        resp = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            max_tokens=1000,
        )
        msg = resp.choices[0].message

        # No tool requested, so the model has the final answer
        if not msg.tool_calls:
            return msg.content or "", log

        # Remember what the model asked for
        messages.append(
            {
                "role": "assistant",
                "content": msg.content,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments,
                        },
                    }
                    for tc in msg.tool_calls
                ],
            }
        )

        # Run each requested tool and send the result back
        for tc in msg.tool_calls:
            try:
                args = json.loads(tc.function.arguments or "{}")
            except json.JSONDecodeError:
                args = {}  # open models sometimes send broken JSON
            log.append({"tool": tc.function.name, "args": args})
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tc.id,
                    "content": run_tool(tc.function.name, args),
                }
            )

    return "(stopped: too many steps)", log


if __name__ == "__main__":
    answer, log = run_agent("Summarize doc1 for me.")
    print("ANSWER:", answer)
    print("TOOL LOG:", log)