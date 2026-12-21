from dotenv import load_dotenv, find_dotenv
from anthropic import Anthropic

load_dotenv(find_dotenv())
client = Anthropic()
MODEL = "claude-haiku-5-5"

# A fake "document store" (our sandbox, nothing real)
DOCS = {
    "doc1": "Q3 meeting notes: launch is on Oct 12. Budget approved. Owner: Priya.",
}

# The tool list that Claude is allowed to see
TOOLS = [
    {
        "name": "read_document",
        "description": "Read a document by its id and return its text.",
        "input_schema": {
            "type": "object",
            "properties": {"doc_id": {"type": "string"}},
            "required": ["doc_id"],
        },
    }
]


def run_tool(name, args):
    """Our code actually runs the tool here."""
    if name == "read_document":
        return DOCS.get(args["doc_id"], "Document not found.")
    return "Unknown tool."


def run_agent(user_msg, system="You are a helpful office assistant."):
    messages = [{"role": "user", "content": user_msg}]
    log = []  # we record every tool call

    for _ in range(6):  # safety limit: at most 6 rounds
        resp = client.messages.create(
            model=MODEL,
            max_tokens=1000,
            system=system,
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": resp.content})

        # No tool requested, so Claude has the final answer
        if resp.stop_reason != "tool_use":
            text = "".join(b.text for b in resp.content if b.type == "text")
            return text, log

        # Claude asked for tool(s): run them and send results back
        results = []
        for block in resp.content:
            if block.type == "tool_use":
                log.append({"tool": block.name, "args": block.input})
                results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": run_tool(block.name, block.input),
                    }
                )
        messages.append({"role": "user", "content": results})

    return "(stopped: too many steps)", log


if __name__ == "__main__":
    answer, log = run_agent("Summarize doc1 for me.")
    print("ANSWER:", answer)
    print("TOOL LOG:", log)