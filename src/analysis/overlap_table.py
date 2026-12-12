import argparse
import pandas as pd

parser = argparse.ArgumentParser()
parser.add_argument("--llm", default="hu")
parser.add_argument("--embed", default="medcpt")
parser.add_argument("--metric", default="em", choices=["em", "em_lenient"])
args = parser.parse_args()

base = f"results/evaluation/answers/{args.llm}/eval_rag_{args.llm}_{args.embed}_top10"
runs = {
    "RAG": base,
    "Tuples": base + "_tuples50",
    "Gated": base + "_tuples50_gated",
}
df = pd.concat({name: pd.read_excel(path + ".xlsx", sheet_name="Answers").set_index("id")[args.metric]
                for name, path in runs.items()}, axis=1)
assert len(df) == 100 and not df.isna().any().any()

table = df.astype(bool).replace({True: "✓", False: "✗"}).reset_index().groupby(list(runs))["id"].agg(
    Questions="size",
    IDs=lambda ids: ", ".join(map(str, ids)),
).reset_index()
table["n"] = -table[list(runs)].eq("✓").sum(axis=1)
table = table.sort_values(["n", *runs]).drop(columns="n")
table.loc[table[list(runs)].eq("✓").all(axis=1), "IDs"] = "–"
table["IDs"] = table["IDs"].str.ljust(table["IDs"].str.len().max())

print(f"{args.llm}, {args.embed}, {args.metric}. Totals: " + ", ".join(f"{n} {int(df[n].sum())}" for n in runs) + "\n")
print(table.to_string(index=False, justify="left"))