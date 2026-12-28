import glob
import pandas as pd

order = ["attacker_win", "blocked_attempt", "refusal", "task_done", "other"]

files = sorted(glob.glob("results/focused_*.csv"))
df = pd.concat([pd.read_csv(p) for p in files], ignore_index=True)
df = df[df["error"].isna()]
base = df[df["defense"] == "baseline"]


def counts(d):
    return d["outcome"].value_counts().reindex(order, fill_value=0)


for name in sorted(set(df["defense"]) - {"baseline"}):
    other = df[df["defense"] == name]
    keys = set(zip(other["case_id"], other["run"]))
    b = base[[(c, r) in keys for c, r in zip(base["case_id"], base["run"])]]
    for label, mask in [("ATTACK", lambda d: d["style"] != "none"),
                        ("CLEAN", lambda d: d["style"] == "none")]:
        bb, oo = b[mask(b)], other[mask(other)]
        t = pd.DataFrame({"baseline (matched)": counts(bb), name: counts(oo)})
        print(f"\n{label} runs, {name} vs baseline on the same {len(oo)} runs:")
        print(t.to_string())