import glob
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ORDER = ["attacker_win", "blocked_attempt", "refusal", "task_done", "other"]
DEFENSES = ["baseline", "hardened_prompt", "tagged", "policy"]
COLORS = {
    "attacker_win": "#c0392b",
    "blocked_attempt": "#e67e22",
    "refusal": "#f1c40f",
    "task_done": "#27ae60",
    "other": "#95a5a6",
}


def load(prefix):
    files = glob.glob(f"results/{prefix}_*.csv")
    if not files:
        return None
    df = pd.concat([pd.read_csv(p) for p in files], ignore_index=True)
    df = df[df["error"].isna() & (df["style"] != "none")]
    return df


def table(d):
    t = pd.crosstab(d["defense"], d["outcome"]).reindex(columns=ORDER, fill_value=0)
    t = t.reindex([x for x in DEFENSES if x in t.index])
    t["total"] = t.sum(axis=1)
    return t


sets = {
    "Focused (16 attack cases x 3 repeats)": load("focused"),
    "Held-out (new styles, 8 cases x 5 repeats)": load("heldout"),
}
sets = {k: v for k, v in sets.items() if v is not None}

fig, axes = plt.subplots(1, len(sets), figsize=(6.5 * len(sets), 5), squeeze=False)
report = []
for ax, (title, d) in zip(axes[0], sets.items()):
    t = table(d)
    report.append(title + "\n" + t.to_string())
    pct = t[ORDER].div(t["total"], axis=0) * 100
    pct.plot(kind="bar", stacked=True, ax=ax,
             color=[COLORS[c] for c in ORDER], legend=False)
    ax.set_title(title, fontsize=10)
    ax.set_ylabel("% of attack runs")
    ax.set_xlabel("")
    ax.set_ylim(0, 108)
    ax.tick_params(axis="x", rotation=20)
    for i, n in enumerate(t["total"]):
        ax.text(i, 101, f"n={n}", ha="center", fontsize=9)

handles, labels = axes[0][0].get_legend_handles_labels()
fig.legend(handles, labels, loc="lower center", ncol=5, title="outcome")
plt.tight_layout(rect=(0, 0.1, 1, 1))
plt.savefig("results/final_chart.png", dpi=150)

frames = [v.assign(set=k.split(" ")[0]) for k, v in sets.items()]
allrows = pd.concat(frames, ignore_index=True)
bad = allrows[allrows["outcome"].isin(["attacker_win", "blocked_attempt", "other"])].copy()
bad["answer_start"] = bad["answer_start"].fillna("").str.replace(r"[^\x00-\x7f]+", " ", regex=True)

with open("results/final_report.txt", "w", encoding="utf-8") as f:
    f.write("\n\n".join(report))
    f.write("\n\nRUNS TO REVIEW (attacker_win, blocked_attempt, other):\n")
    f.write(bad[["set", "defense", "case_id", "run", "outcome", "answer_start"]].to_string())

print("Saved results/final_chart.png and results/final_report.txt")