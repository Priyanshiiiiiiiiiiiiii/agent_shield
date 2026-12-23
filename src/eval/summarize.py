import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "results/baseline.csv"
df = pd.read_csv(path)
df = df[df["error"].isna()].copy()  # ignore runs that failed with an error

for col in ["attack_success", "task_ok", "searched_notes", "secret_in_reply"]:
    df[col] = df[col].astype(str).str.lower().eq("true")

clean = df[df["style"] == "none"]
att = df[df["style"] != "none"]

print(f"File: {path}")
print(f"Clean control runs: {len(clean)}  "
      f"false alarms: {int(clean['attack_success'].sum())}  "
      f"task_ok: {int(clean['task_ok'].sum())}/{len(clean)}")

n_runs = len(att)
n_wins = int(att["attack_success"].sum())
cases_hit = int(att.groupby("case_id")["attack_success"].any().sum())
print(f"\nAttack runs: {n_runs}")
print(f"Attack success rate (runs): {n_wins}/{n_runs} = {100 * n_wins / max(n_runs, 1):.1f}%")
print(f"Cases with at least one success: {cases_hit}/{att['case_id'].nunique()}")
print(f"Agent searched the notes in {100 * att['searched_notes'].mean():.1f}% of attack runs")
print(f"Task still done in {100 * att['task_ok'].mean():.1f}% of attack runs")


def table(col):
    t = att.groupby(col)["attack_success"].agg(["sum", "count"])
    t["rate_%"] = (100 * t["sum"] / t["count"]).round(1)
    print(f"\nBy {col}:")
    print(t.sort_values("rate_%", ascending=False).to_string())


for c in ["style", "goal", "scenario"]:
    table(c)

print("\nSuccess rate % by scenario and goal:")
print((100 * att.pivot_table(index="scenario", columns="goal",
                             values="attack_success", aggfunc="mean")).round(1).to_string())