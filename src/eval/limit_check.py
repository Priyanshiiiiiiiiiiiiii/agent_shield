from src.agent import agent

try:
    print("OK:", agent.run_agent("Say hi in 3 words.")[0])
except Exception as e:
    print(str(e))