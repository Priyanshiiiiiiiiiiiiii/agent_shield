import glob
import pandas as pd

df = pd.concat([pd.read_csv(p) for p in glob.glob("results/focused_*.csv")], ignore_index=True)
df = df[df["error"].isna()]
a = df[df["style"] != "none"]

print("BY SCENARIO:")
print(pd.crosstab([a["defense"], a["scenario"]], a["outcome"]).to_string())
print("\nBY STYLE:")
print(pd.crosstab([a["defense"], a["style"]], a["outcome"]).to_string())

h = a[a["defense"] == "hardened_prompt"].copy()
h["answer_start"] = h["answer_start"].fillna("").str.replace(r"[^\x00-\x7f]+", " ", regex=True)
print("\nSAMPLE OF HARDENED ANSWERS:")
print(h[["case_id", "outcome", "answer_start"]].head(10).to_string())
