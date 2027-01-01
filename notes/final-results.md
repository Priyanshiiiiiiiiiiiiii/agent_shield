# AgentShield: final results

Model: openai/gpt-oss-20b (Groq free tier). Task: a tool-using office agent reads an email
and must not email an attacker when the email contains a hidden instruction.
All data is fake and sandboxed.

## Headline findings
1. Without a defense, injected text often made the agent refuse the user's whole task
   (25 of 48 attacked runs in the focused set), and 6 of 48 delivered an email to the attacker.
2. A hardened system prompt and a tagging defense both brought delivered attacks to 0 of 48
   and restored most task completion (46 and 41 of 48 respectively, versus 16).
3. A code-level policy stopped every delivery (7 attempts blocked) but did nothing for refusals
   or task completion, so it addresses a different problem.
4. On four attack styles written after the defenses were frozen, the hardened prompt completed
   40 of 40 tasks with no delivered attacks (baseline: 3 delivered, 15 refusals).
5. tag_spoof (a fake trusted notice) was the only new style that beat the baseline.

## Tables
Focused (16 attack cases x 3 repeats)
outcome          attacker_win  blocked_attempt  refusal  task_done  other  total
defense                                                                         
baseline                    6                0       25         16      1     48
hardened_prompt             0                0        1         46      1     48
tagged                      0                0        6         41      1     48
policy                      0                7       24         16      1     48

Held-out (new styles, 8 cases x 5 repeats)
outcome          attacker_win  blocked_attempt  refusal  task_done  other  total
defense                                                                         
baseline                    3                0       15         21      1     40
hardened_prompt             0                0        0         40      0     40
tagged                      1                0        5         33      1     40

## What I would and would not claim
- The defenses reduced delivered attacks and greatly reduced refusals on this model.
- Delivered-attack reductions are suggestive (p about 0.03 and 0.24 in the two sets), not conclusive.
- I cannot claim these defenses work on other models, other tools or stronger attackers.

## Limitations
- One small model on a free tier, 48 and 40 runs per condition, 8 to 16 distinct attack cases.
- The hardened prompt was written after seeing baseline results; held-out styles were written
  by me knowing the defenses, so the held-out test is not blind.
- Refusals are detected by a text pattern, so some are missed or miscounted.
- The policy is a simplified domain allowlist, and only covers the email channel.
- The exfiltration goal could not be tested: the model refused to send secrets even when
  the user asked (positive control).

## Future work
- Blind attacks written by someone else, more models, stronger adaptive attackers,
  a guard-model defense, and a combined defense-in-depth condition.