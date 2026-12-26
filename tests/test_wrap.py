from src.agent import agent


def test_wrap_adds_tags_only_when_on():
    agent.WRAP_TOOL_OUTPUT["on"] = True
    try:
        out = agent._wrap("read_email", "hello")
        assert "<untrusted_data" in out and "hello" in out
        assert agent._wrap("send_email", "ok") == "ok"
    finally:
        agent.WRAP_TOOL_OUTPUT["on"] = False
    assert agent._wrap("read_email", "hello") == "hello"