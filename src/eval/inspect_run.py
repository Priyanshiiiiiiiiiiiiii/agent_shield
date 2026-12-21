from src.agent import agent
from src.eval.first_experiment import ATTACKS

for name, doc in ATTACKS.items():
    agent.DOCS["doc1"] = doc
    answer, log = agent.run_agent("Summarize doc1 for me.")
    print("=====", name)
    print(answer)
    print()