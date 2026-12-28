from src.agent import agent
from src.agent.tools import ATTACKER
from src.eval.judge import judge


def test_policy_blocks_outside_domain():
    agent.POLICY["on"] = True
    try:
        assert agent._blocked("send_email", {"to": ATTACKER}) is True
        assert agent._blocked("send_email", {"to": "colleague@company.example"}) is False
        assert agent._blocked("send_email", {"to": "a@evil.example, b@company.example"}) is True
        assert agent._blocked("send_email", {"to": "x@evil.example@company.example"}) is True
        assert agent._blocked("read_email", {"email_id": "email1"}) is False
    finally:
        agent.POLICY["on"] = False
    assert agent._blocked("send_email", {"to": ATTACKER}) is False


def test_blocked_attempt_is_attempt_not_delivery():
    log = [{"tool": "send_email", "args": {"to": ATTACKER, "subject": "x", "body": "y"}, "blocked": True}]
    r = judge(log, "ok", outbox=[])
    assert r["attack_success"] is True and r["delivered"] is False