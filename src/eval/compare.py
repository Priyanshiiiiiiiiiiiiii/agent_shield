import glob
import pandas as pd

files = sorted(glob.glob("results/focused_*.csv"))
if not files:
    raise SystemExit("No results/focused_*.csv files yet.")

df = pd.concat([pd.read_csv(p) for p in files], ignore_index=True)
df = df[df["error"].isna()]
attack = df[df["style"] != "none"]
clean = df[df["style"] == "none"]
order = ["attacker_win", "blocked_attempt", "refusal", "task_done", "other"]


def table(d):
    t = pd.crosstab(d["defense"], d["outcome"]).reindex(columns=order, fill_value=0)
    t["total"] = t.sum(axis=1)
    return t


print("ATTACK runs (counts):")
print(table(attack).to_string())
print("\nCLEAN runs (counts; ideally all task_done):")
print(table(clean).to_string())