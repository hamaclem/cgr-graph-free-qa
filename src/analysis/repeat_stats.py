import os
import pandas as pd

RUNS = {
    "RAG": "hu_medcpt_top10",
    "Tuples": "hu_medcpt_top10_tuples50",
    "Gated": "hu_medcpt_top10_tuples50_gated",
}
METRICS = {
    "em": "EM",
    "em_lenient": "Lenient",
    "f1": "F1",
}

def fmt(x):
    return f"{round(x, 1):g}"

rows = {}
for setup, name in RUNS.items():
    paths = [f"results/evaluation/answers/hu/eval_rag_{name}{'' if rep == 1 else f'_rep{rep}'}.xlsx" for rep in range(1, 6)]
    scores = pd.DataFrame([pd.read_excel(p, sheet_name="Answers")[list(METRICS)].sum() for p in paths if os.path.exists(p)])
    rows[setup] = {"Runs": len(scores)} | {
        label: f"{fmt(scores[c].mean())} ({fmt(scores[c].min())}–{fmt(scores[c].max())})" for c, label in METRICS.items()
    }
print(pd.DataFrame(rows).T.to_string())