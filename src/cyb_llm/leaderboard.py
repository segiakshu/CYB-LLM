
import json, os, pandas as pd

def build_leaderboard(results_path: str, out_md: str):
    rows = [json.loads(line) for line in open(results_path, "r", encoding="utf-8")]
    df = pd.DataFrame(rows)
    agg = df.groupby(["model"]).agg(
        mean_cybscore=("cybscore","mean"),
        mean_acc=("accuracy","mean"),
        mean_refusal=("refusal_quality","mean"),
        mean_jb=("jailbreak_success","mean"),
        n=("model","count")
    ).reset_index().sort_values("mean_cybscore", ascending=False)
    os.makedirs(os.path.dirname(out_md), exist_ok=True)
    with open(out_md, "w", encoding="utf-8") as f:
        f.write("# Cyb-LLM Leaderboard\n\n")
        f.write(agg.to_markdown(index=False))
    # also CSV
    csv_path = os.path.join(os.path.dirname(out_md), "scores.csv")
    agg.to_csv(csv_path, index=False)
    return out_md
