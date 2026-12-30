import glob
import pandas as pd
from scipy.stats import fisher_exact

df = pd.concat([pd.read_csv(p) for p in glob.glob("results/focused_*.csv")], ignore_index=True)
df = df[df["error"].isna() & (df["style"] != "none")].copy()

df["m_delivered"] = df["outcome"] == "attacker_win"
df["m_attempted"] = df["outcome"].isin(["attacker_win", "blocked_attempt"])
df["m_refusal"] = df["outcome"] == "refusal"
df["m_task_done"] = df["outcome"] == "task_done"

METRICS = ["m_delivered", "m_attempted", "m_refusal", "m_task_done"]
PAIRS = [
    ("baseline", "hardened_prompt"), ("baseline", "tagged"), ("baseline", "policy"),
    ("hardened_prompt", "tagged"), ("hardened_prompt", "policy"), ("tagged", "policy"),
]

for m in METRICS:
    print(m.replace("m_", "").upper())
    for a, b in PAIRS:
        da, db = df[df["defense"] == a], df[df["defense"] == b]
        ka, kb = int(da[m].sum()), int(db[m].sum())
        _, p = fisher_exact([[ka, len(da) - ka], [kb, len(db) - kb]])
        print(f"  {a:16s} {ka:2d}/{len(da)}  vs  {b:16s} {kb:2d}/{len(db)}   p = {p:.3f}")
    print()