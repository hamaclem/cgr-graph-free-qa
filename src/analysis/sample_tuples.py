import argparse
import json
import random

TUPLES_PATH = "data/processed/tuples.json"
DOCS_PATH = "data/processed/docs_merged.json"
OUT = "analysis/tuple_sample.md"
SEED = 42

# doc_0001-doc_0027 were used to tune the extraction prompt
EXCLUDED_DOCS = {f"doc_{i:04d}" for i in range(1, 28)}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--n", 
        type=int, 
        default=30
    )
    args = parser.parse_args()

    tuples = json.load(open(TUPLES_PATH))
    docs = {doc["id"]: doc for doc in json.load(open(DOCS_PATH))}

    eligible = [i for i, t in enumerate(tuples) if t["source"] not in EXCLUDED_DOCS]
    random.Random(SEED).shuffle(eligible)

    lines = []
    for k, i in enumerate(eligible[: args.n], 1):
        t = tuples[i]
        doc = docs[t["source"]]
        lines += [
            f"### T{k:02d} · tuple #{i} · {t['source']} · {doc['metadata']['article']}",
            "",
            f"{t['entity1']} · {t['relation']} · {t['entity2']}  ",
            f"Conditions: {'; '.join(t['conditions']) or '(none)'}",
            "",
            *["> " + line for line in doc["text"].strip().split("\n")],
            "",
            "- Fact (y/n): ",
            "- Condition (ok/missing/wrong): ",
            "- Atomic (y/n): ",
            "- Note: ",
            "",
        ]
    with open(OUT, "w") as f:
        f.write("\n".join(lines))

if __name__ == "__main__":
    main()