# Step 11: policy layer (prediction, written before the run)
The policy uses the baseline prompt, so the model is not more robust. I expect:
- attacker_win drops to 0, because the email is blocked in code
- blocked_attempt shows roughly the baseline's 6 wins (the model is still fooled)
- refusals stay near the baseline's 25, since the prompt is unchanged
- clean runs: legitimate replies to colleague@company.example still go through

