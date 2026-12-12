import os
import re
import sys
import json
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sample_hops lives here
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rag"))  # load_texts and eval_rag live in src/rag
from load_texts import TUPLES_PATH, tuple_to_text
from eval_rag import normalize_answer, ALIASES
from sample_hops import title, mentions, DOCS_PATH

RUN = "hu_medcpt_top10_tuples50_gated"   # main system: MedCPT gated Tuple-RAG, HU-LLM3
OTHER_RUNS = {
    "Standard k10": "hu_medcpt_top10",
    "Standard k16": "hu_medcpt_top16",
    "Tuple-RAG": "hu_medcpt_top10_tuples50",
    "Tuples only": "hu_medcpt_tuplesonly50",
    "Tuples only, gated": "hu_medcpt_tuplesonly50_gated",
    "Oracle chunks": "hu_oracle_top100",
    "Oracle + tuples": "hu_oracle_top100_tuples310",
    "Oracle + tuples, gated": "hu_oracle_top100_tuples310_gated",
    "Zero-shot (CoT)": "hu_zeroshot_cot",
    "GPT-5.2 Standard": "gpt5.2_medcpt_top10",
    "GPT-5.2 gated": "gpt5.2_medcpt_top10_tuples50_gated"
}
# hard core: wrong (strict EM) in every Standard / Tuple-RAG / gated run of these generator + embedder pairs
HARD_RUNS = [f"{p}_top10{s}" for p in ["hu_medcpt", "hu_hu", "qwen2.5_medcpt", "gpt5.2_medcpt"] for s in ["", "_tuples50", "_tuples50_gated"]]
TOP_K = 10
TUPLES_K = 50
CACHE_PATH = "data/processed/condition_evals.json"
QUESTIONS_PATH = "data/raw/condmedqa.xlsx"
OUT = "analysis/error_sheet.md"
RATING = ["Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined)", "Secondary category (optional)", "Note"]

def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]

def marks(text, gold, model):
    return ("★" if mentions(text, gold) else "") + ("◆" if mentions(text, model) else "")

def tuple_line(i, t, evals, gold, model, rank=None):
    verdicts = "; ".join(f"{c} → {json.dumps(evals[c]) if c in evals else 'not evaluated'}" for c in t.get("conditions") or [])
    return f"- #{i}" + (f" · rank {rank}" if rank else "") + f" {marks(tuple_to_text(t), gold, model)}: {tuple_to_text(t)} · verdicts: {verdicts or 'none'}"

def marked_context(text, gold, model):
    # sentences naming either answer, with one sentence before and after
    sents = sentences(text)
    hits = {j for j, s in enumerate(sents) if marks(s, gold, model)}
    keep = sorted({k for j in hits for k in (j - 1, j, j + 1) if 0 <= k < len(sents)})
    return [f"  {marks(sents[k], gold, model) or '·'} {sents[k]}" for k in keep]

def callout(heading, lines):
    return [f"> [!note]- {heading}", *[f"> {l}" for l in (lines or ["none"])], ""]

def old_ratings():
    if not os.path.exists(OUT):
        return {}
    ratings = {}
    for case in re.split(r"^### ", open(OUT, encoding="utf-8").read(), flags=re.M)[1:]:
        qid = re.search(r"question (\d+)", case).group(1)
        ratings[qid] = {f: m.group(1) for f in RATING if (m := re.search(rf"^- {re.escape(f)}: *(.*)$", case, re.M))}
    return ratings

def main():
    tuples = json.load(open(TUPLES_PATH))
    docs = json.load(open(DOCS_PATH))
    cache = json.load(open(CACHE_PATH))
    ratings = old_ratings()
    by_doc = {}
    for i, t in enumerate(tuples):
        by_doc.setdefault(t["source"], []).append(i)

    load = lambda name: pd.read_excel(f"results/evaluation/answers/{name.split('_')[0]}/eval_rag_{name}.xlsx", keep_default_na=False).set_index("id")
    main_df, others = load(RUN), {label: load(name) for label, name in OTHER_RUNS.items()}
    hard = set.intersection(*(set(df.index[df["em"] == 0]) for df in map(load, HARD_RUNS)))
    reps = [load(f"{RUN}_rep{r}") for r in range(2, 6)]  # run 1 = RUN
    responses = pd.read_excel(f"results/answers/hu/answers_{RUN}.xlsx", keep_default_na=False).set_index("id")["r"]
    questions = pd.read_excel(QUESTIONS_PATH).set_index("id")
    chunk_df = pd.read_excel("results/retrieval/retrieval_results_medcpt.xlsx")
    tuple_df = pd.read_excel("results/retrieval/retrieval_results_medcpt_tuples.xlsx")

    lines = ["★ names the gold answer, ◆ the model answer.", ""]
    wrong = main_df[main_df["em_lenient"] == 0]
    for k, (qid, row) in enumerate(wrong.iterrows(), 1):
        gold = {normalize_answer(row.ground_truth)} | ALIASES.get(normalize_answer(row.ground_truth), set())
        model = {normalize_answer(row.a)} - {""}
        evals = cache.get(row.q, {})
        rating = ratings.get(str(qid), {})

        chunks = chunk_df[chunk_df["query"] == row.q].sort_values("rank").head(TOP_K)
        chunk_lines = []
        for r, article, section, text in chunks[["rank", "article", "section", "text"]].values:
            chunk_lines += [f"- rank {r} · {article} › {section} {marks(text, gold, model)}", *marked_context(text, gold, model)]

        top = tuple_df[tuple_df["query"] == row.q].sort_values("rank").head(TUPLES_K)[["rank", "tuple_index"]].values
        dropped = lambda i: any(evals.get(c) is False for c in tuples[i].get("conditions") or [])
        kept_lines = [tuple_line(i, tuples[i], evals, gold, model, r) for r, i in top if not dropped(i)]
        dropped_lines = [tuple_line(i, tuples[i], evals, gold, model, r) for r, i in top if dropped(i)]
        retrieved = {i for _, i in top}
        unretrieved = [tuple_line(i, t, evals, gold, model) for i, t in enumerate(tuples) if i not in retrieved and mentions(tuple_to_text(t), gold)]

        gold_articles = [title(questions.loc[qid, "wiki1"]), title(questions.loc[qid, "wiki2"])]
        source_lines = []
        for d in docs:
            if title(d["metadata"]["article"]) in gold_articles and mentions(d["text"], gold):
                source_lines += [f"**{d['id']}** · {d['metadata']['article']} › {' › '.join(d['metadata']['section_path'])}",
                                 *marked_context(d["text"], gold, model), "  Tuples from this passage:",
                                 *[f"  {tuple_line(i, tuples[i], evals, gold, model)}" for i in by_doc.get(d["id"], [])]]

        right = lambda df: "–" if qid not in df.index else ("✓" if df.loc[qid, "em_lenient"] else "✗")
        lines += [
            f"### E{k:02d} · question {qid}",
            "",
            f"> {row.q}",
            "",
            f"Gold: **{row.ground_truth}** · Model: **{row.a}**",
            "",
            f"Gated repeats: right (lenient) in {sum(int(df.loc[qid, 'em_lenient']) for df in reps)} of the other 4 runs."
            + (" **Hard core:** wrong (strict) in all Standard / Tuple-RAG / gated runs of HU-LLM3 (MedCPT, HU), Qwen2.5 and GPT-5.2." if qid in hard else ""),
            "",
            "| Run | Answer | Correct |",
            "|---|---|---|",
            *[f"| {label} | {df.loc[qid, 'a'] if qid in df.index else '–'} | {right(df)} |" for label, df in others.items()],
            "",
            *[f"- {f}: {rating.get(f, '')}" for f in RATING],
            "",
            *callout("Model response", str(responses.get(qid, "")).splitlines()),
            *callout(f"Top-{TOP_K} chunks (marked sentences with their neighbours)", chunk_lines),
            *callout(f"Kept tuples ({len(kept_lines)} of {len(top)})", kept_lines),
            *callout(f"Dropped tuples ({len(dropped_lines)} of {len(top)})", dropped_lines),
            *callout(f"Tuples in the whole store naming the gold answer, not retrieved ({len(unretrieved)})", unretrieved),
            *callout("Gold-article passages naming the gold answer, with their tuples", source_lines),
        ]

    with open(OUT, "w") as f:
        f.write("\n".join(lines))

if __name__ == "__main__":
    main()