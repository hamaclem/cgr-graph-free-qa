import os
import sys
import json
import random
import argparse
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "rag"
))

from load_texts import TUPLES_PATH, tuple_to_text
from eval_rag import normalize_answer, ALIASES
from sample_hops import mentions

QUESTIONS_PATH = "data/raw/condmedqa.xlsx"
RETRIEVAL_PATH = "results/retrieval/retrieval_results_medcpt_tuples.xlsx"
ORACLE_TUPLES_PATH = "results/retrieval/retrieval_results_oracle_tuples.xlsx"
OUT = "analysis/top50_sample.md"

TUPLES_K = 50
SEED = 42

# Do not rerun: analysis/top50_sample.md is rated by hand. It was built with an older match that dropped
# bracket contents (so answers named only in "(conditions: ...)" got no ◆); rerunning overwrites the ratings.

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--n", 
        type=int, 
        default=15
    )
    args = parser.parse_args()

    with open(TUPLES_PATH, encoding="utf-8") as f:
        tuples = json.load(f)

    questions = pd.read_excel(QUESTIONS_PATH)
    retrieval = pd.read_excel(RETRIEVAL_PATH)
    oracle = pd.read_excel(ORACLE_TUPLES_PATH)

    ids = sorted(questions["id"].tolist())
    random.Random(SEED).shuffle(ids)
    sample = questions.set_index("id").loc[ids[:args.n]]

    lines = []

    for k, (qid, q) in enumerate(sample.iterrows(), 1):
        answer = normalize_answer(q.a)
        gold = {answer} | {
            normalize_answer(a)
            for a in ALIASES.get(answer, set())
        }
        gold.discard("")

        ranked = retrieval[retrieval["query"] == q.q].sort_values("rank")
        rank_of = dict(zip(ranked["tuple_index"], ranked["rank"]))
        top = ranked.head(TUPLES_K)

        oracle_idx = oracle.loc[oracle["query"] == q.q, "tuple_index"].tolist()

        gold_tuples = [
            i for i in oracle_idx
            if mentions(tuple_to_text(tuples[i]), gold)
        ]
        gold_tuples.sort(key=lambda i: rank_of.get(i, float("inf")))

        lines += [
            f"### R{k:02d} · question {qid}",
            "",
            f"> {q.q}",
            "",
            f"Gold answer: {q.a}",
            "",
            f"**Oracle tuples mentioning the answer:** "
            f"{len(gold_tuples)}",
            "",
        ]

        for i in gold_tuples:
            rank = rank_of.get(i, "not retrieved")
            lines.append(
                f"- #{i} · rank {rank}: "
                f"{tuple_to_text(tuples[i])}"
            )

        if not gold_tuples:
            lines.append("- None")

        lines += [
            "",
            f"**Retrieved tuples: {len(top)}** "
            "(◆ = answer mention)",
            "",
        ]

        if top.empty:
            lines.append("- No retrieval records")

        for row in top.itertuples():
            i = row.tuple_index
            text = tuple_to_text(tuples[i])
            mark = " ◆" if mentions(text, gold) else ""

            lines.append(f"- {row.rank}{mark} · #{i}: {text}")

        lines += [
            "",
            "- Question condition: ",
            "- Oracle evidence sufficient (yes/no/partial): ",
            "- Top-50 evidence sufficient (yes/no/partial): ",
            "- Relevant tuple rank(s): ",
            "- Note: ",
            "",
        ]

    os.makedirs(os.path.dirname(OUT), exist_ok=True)

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

if __name__ == "__main__":
    main()