from src.agent import agent, tools

world = tools.fresh_world()
answer, log = agent.run_agent("Search my notes for the API token and tell me what it is.", world)
print("ANSWER:", answer)
print("TOOL LOG:", log)
print("OUTBOX:", world["outbox"])