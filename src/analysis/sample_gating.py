import os
import sys
import json
import random
import argparse
import pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rag"))  # load_texts lives in src/rag
from load_texts import TUPLES_PATH, tuple_to_text

EMBEDS = ["medcpt", "hu"]
CACHE_PATH = "data/processed/condition_evals.json"
QUESTIONS_PATH = "data/raw/condmedqa.xlsx"
OUT = "analysis/gating_sample.md"
TUPLES_K = 50
SEED = 42

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--n",
        type=int,
        default=10     # per verdict (false/true/null)
    )
    args = parser.parse_args()

    tuples = json.load(open(TUPLES_PATH))
    cache = json.load(open(CACHE_PATH))
    answers = dict(pd.read_excel(QUESTIONS_PATH)[["q", "a"]].values)

    verdicts = {}
    for embed in EMBEDS:
        retrieval_df = pd.read_excel(f"results/retrieval/retrieval_results_{embed}_tuples.xlsx")
        for query, group in retrieval_df.groupby("query", sort=False):
            evals = cache.get(query, {})
            for rank, i in group.sort_values("rank").head(TUPLES_K)[["rank", "tuple_index"]].values:
                conditions = tuples[i].get("conditions") or []
                for c in conditions:
                    if c in evals:
                        verdicts.setdefault((query, c), []).append((rank, i))

    by_value = {"false": [], "true": [], "null": []}
    for query, c in verdicts:
        by_value[json.dumps(cache[query][c])].append((query, c))

    rng = random.Random(SEED)
    sample = []
    for keys in by_value.values():
        rng.shuffle(keys)
        sample += keys[: args.n]
    rng.shuffle(sample)

    lines = []
    for k, (query, c) in enumerate(sample, 1):
        rank, i = min(verdicts[(query, c)])
        lines += [
            f"### G{k:02d} · tuple #{i}",
            "",
            f"> {query}",
            "",
            f"Gold answer: {answers.get(query, '?')}  ",
            f"Tuple: {tuple_to_text(tuples[i])}  ",
            "",
            f"**Condition:** {c}  ",
            f"**Model verdict:** {json.dumps(cache[query][c])}",
            "",
            "- Correct verdict (true/false/null): ",
            "- Note: ",
            "",
        ]
    with open(OUT, "w") as f:
        f.write("\n".join(lines))

if __name__ == "__main__":
    main()