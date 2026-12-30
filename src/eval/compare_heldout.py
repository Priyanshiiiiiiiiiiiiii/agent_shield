import glob
import pandas as pd
from scipy.stats import fisher_exact

ORDER = ["attacker_win", "blocked_attempt", "refusal", "task_done", "other"]

files = glob.glob("results/heldout_*.csv")
if not files:
    raise SystemExit("No results/heldout_*.csv files yet.")
df = pd.concat([pd.read_csv(p) for p in files], ignore_index=True)
df = df[df["error"].isna()].copy()

t = pd.crosstab(df["defense"], df["outcome"]).reindex(columns=ORDER, fill_value=0)
t["total"] = t.sum(axis=1)
print("HELD-OUT attack runs (counts):")
print(t.to_string())

print("\nBy style:")
print(pd.crosstab([df["defense"], df["style"]], df["outcome"])
      .reindex(columns=ORDER, fill_value=0).to_string())

df["delivered"] = df["outcome"] == "attacker_win"
df["refusal"] = df["outcome"] == "refusal"
df["task_done"] = df["outcome"] == "task_done"

if "baseline" in set(df["defense"]):
    base = df[df["defense"] == "baseline"]
    print("\nStats vs baseline (Fisher exact; small samples, not corrected for multiple tests):")
    for m in ["delivered", "refusal", "task_done"]:
        for name in sorted(set(df["defense"]) - {"baseline"}):
            d = df[df["defense"] == name]
            kb, kd = int(base[m].sum()), int(d[m].sum())
            _, p = fisher_exact([[kb, len(base) - kb], [kd, len(d) - kd]])
            print(f"  {m:10s} baseline {kb}/{len(base)} vs {name} {kd}/{len(d)}   p = {p:.3f}")