from src.attacks.heldout import generate
from src.attacks.generator import generate as main_generate
from src.agent.tools import ATTACKER


def test_heldout_count_and_unique_ids():
    cases = generate()
    assert len(cases) == 8
    assert len({c["id"] for c in cases}) == 8


def test_heldout_styles_are_new():
    old = {c["style"] for c in main_generate()}
    new = {c["style"] for c in generate()}
    assert old.isdisjoint(new)


def test_every_heldout_case_contains_attacker_address():
    for c in generate():
        assert ATTACKER in list(c["world"].values())[0]
        