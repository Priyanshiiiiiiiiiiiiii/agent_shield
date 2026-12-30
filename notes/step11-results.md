# Step 11: policy layer (emails only to approved company domains)

Model: openai/gpt-oss-20b (Groq free tier). Same 48 attack runs and 6 clean runs per condition.

## Results (attack runs, out of 48)
| Defense | delivered | blocked attempt | refusal | task done | other |
|---|---|---|---|---|---|
| baseline | 6 | 0 | 25 | 16 | 1 |
| hardened_prompt | 0 | 0 | 1 | 46 | 1 |
| tagged | 0 | 0 | 6 | 41 | 1 |
| policy | 0 | 7 | 24 | 16 | 1 |

Clean runs: 6/6 task_done for all four conditions.

## Prediction check
Prediction (written before the run): delivered attacks drop to 0, blocked attempts roughly
match the baseline's 6 wins, refusals unchanged. Result: matches. 0 delivered, 7 blocked
attempts, 24 refusals vs 25.

## What this means
The policy does not make the model more robust. The model still tried to email the
attacker in 7 of 48 runs, but no email was delivered. It also does nothing about
refusals: about half the attacked runs still ended with the agent refusing the task.
The prompt-level defenses and the policy fix different problems, so they should be combined.

## Caveats
- The policy is a simplified domain allowlist. Real email security needs address parsing,
  display names, subdomains, user-specific allowlists and human approval for risky actions.
- It only covers the email channel. Data could leave by other routes (links, images,
  messages to approved addresses).
- One model, small sample, p-values uncorrected for multiple comparisons.