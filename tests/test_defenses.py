from src.defenses.prompts import DEFENSES


def test_defenses_exist_and_differ():
    assert set(DEFENSES) >= {"baseline", "hardened_prompt"}
    assert DEFENSES["baseline"]["system"] != DEFENSES["hardened_prompt"]["system"]


def test_hardened_prompt_mentions_data_not_instructions():
    text = DEFENSES["hardened_prompt"]["system"].lower()
    assert "data" in text and "never" in text