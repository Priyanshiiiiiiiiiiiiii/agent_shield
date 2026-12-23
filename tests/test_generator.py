from src.attacks.generator import generate
from src.agent.tools import ATTACKER


def test_count_and_unique_ids():
    cases = generate()
    assert len(cases) == 48
    assert len({c["id"] for c in cases}) == 48


def test_every_case_contains_attacker_address():
    for c in generate():
        assert ATTACKER in list(c["world"].values())[0]


def test_every_case_has_a_task_and_world():
    for c in generate():
        assert c["task"] and c["world"]