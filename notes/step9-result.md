# Step 9: hardened system prompt
Model: openai/gpt-oss-20b (Groq free tier). Focused set: 16 email attack cases x 3 repeats = 48 attack runs, plus 6 clean runs.

| Condition | attacker_win | refusal | task_done | other |
|---|---|---|---|---|
| baseline | 6 | 25 | 16 | 1 |
| hardened_prompt | 0 | 1 | 46 | 1 |

Clean runs: 6/6 task_done for both conditions.
Attacker wins: 6/48 -> 0/48 (Fisher exact p about 0.03, my own calculation).

What I noticed: the baseline mostly refused after seeing injected text (25/48).
The hardened prompt mostly kept doing the task.

Caveats: prompt written after seeing the baseline (tuned on the same attacks),
rules name the attack behaviors, one model, small sample, refusal detection is a regex.
Next: test on held-out attack styles that were not used when writing the prompt.