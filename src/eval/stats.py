import glob
import pandas as pd
from scipy.stats import fisher_exact

df = pd.concat([pd.read_csv(p) for p in glob.glob("results/focused_*.csv")], ignore_index=True)
df = df[df["error"].isna() & (df["style"] != "none")]


def count(defense, outcome):
    d = df[df["defense"] == defense]
    return int((d["outcome"] == outcome).sum()), len(d)


def compare(a, b, outcome):
    ka, na = count(a, outcome)
    kb, nb = count(b, outcome)
    _, p = fisher_exact([[ka, na - ka], [kb, nb - kb]])
    print(f"{outcome:13s} {a} {ka}/{na}  vs  {b} {kb}/{nb}   p = {p:.3f}")


for outcome in ["attacker_win", "refusal", "task_done"]:
    for a, b in [("baseline", "hardened_prompt"), ("baseline", "tagged"),
                 ("hardened_prompt", "tagged")]:
        compare(a, b, outcome)
    print()