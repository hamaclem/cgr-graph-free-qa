import os
import re
import sys
import json
import random
import urllib.parse
import pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rag"))
from load_texts import TUPLES_PATH, tuple_to_text
from eval_rag import normalize_answer, ALIASES

QUESTIONS_PATH = "data/raw/condmedqa.xlsx"
DOCS_PATH = "data/processed/docs_merged.json"
REDIRECTS = {"aids": "management of hiv/aids", "perfusion scan": "ventilation/perfusion scan"}
STOPWORDS = set("""a an the and or of in on for with without to from by as at is are was were be been being who whom which what when where why how
this that these those it its their there than then patient patients person people adult adults treatment therapy treat treated
preferred recommended used use first line second choice option alternative best most should can cannot could would may not no
has have had due cause caused also other another type form severe mild known history suspected drug drugs take taking induced medication medications""".split())
HOP_PASSAGES = 3   # condition-hop passages shown per gold article

SEED = 42
N = 20
OUT = "analysis/hop_sample.md"
RATING = ["Answer hop in corpus (yes / partly / no)",
          "Answer hop extracted (yes / partly / no)",
          "Condition hop in corpus (yes / partly / no)",
          "Condition hop extracted (yes / partly / no)",
          "Note"]

def title(x):
    title = urllib.parse.unquote(str(x).rsplit("/wiki/", 1)[-1]).replace("_", " ").casefold()
    return REDIRECTS.get(title, title)

def mentions(text, terms):
    text = f" {normalize_answer(re.sub(r'[()]', ' ', str(text)))} "   # keep bracket contents
    return any(f" {t} " in text for t in terms)

def keywords(text, exclude=()):
    words = set(normalize_answer(re.sub(r"[()]", " ", str(text))).split())
    return {w for w in words if len(w) > 2 and w not in STOPWORDS and w not in exclude}

def old_ratings():
    if not os.path.exists(OUT):
        return {}
    ratings = {}
    for case in re.split(r"^### ", open(OUT, encoding="utf-8").read(), flags=re.M)[1:]:
        qid = re.search(r"Question (\d+)", case).group(1)
        ratings[qid] = {f: line[len(f) + 3:].strip() for line in case.splitlines() for f in RATING if line.startswith(f"- {f}:")}
    return ratings

def passage(doc, doc_tuples, tuples, heading):
    return [f"> [!note]- {heading}", *[f"> {l}" for l in doc["text"].splitlines() if l.strip()], ">",
            *[f"> - #{i}: {tuple_to_text(tuples[i])}" for i in doc_tuples], ""]

def main():
    with open(TUPLES_PATH, encoding="utf-8") as f:
        tuples = json.load(f)
    with open(DOCS_PATH, encoding="utf-8") as f:
        docs = json.load(f)
    questions = pd.read_excel(QUESTIONS_PATH)
    ratings = old_ratings()

    by_doc = {}
    for i, t in enumerate(tuples):
        by_doc.setdefault(t["source"], []).append(i)

    ids = sorted(random.Random(SEED).sample(sorted(questions["id"]), N))
    lines = []
    for n, question in enumerate(questions[questions["id"].isin(ids)].itertuples(), 1):
        answer = normalize_answer(question.a)
        aliases = ALIASES.get(answer, set())
        gold = {answer} | aliases
        gold_articles = sorted({title(question.wiki1), title(question.wiki2)})
        gold_docs = [d for d in docs if title(d["metadata"]["article"]) in gold_articles]
        hit_docs = [d for d in gold_docs if mentions(d["text"], gold)]

        lines += [f"### H{n:02d} · Question {question.id}", "", f"> {question.q}", "",
                  f"Gold answer: {question.a}", f"Aliases: {', '.join(sorted(aliases)) or 'None'}",
                  f"Gold articles: {' · '.join(gold_articles)}", "",
                  f"**Answer hop: passages naming the gold answer ({len(hit_docs)})**", ""]
        for doc in hit_docs:
            doc_tuples = by_doc.get(doc["id"], [])
            marked = sum(mentions(tuple_to_text(tuples[i]), gold) for i in doc_tuples)
            lines += passage(doc, doc_tuples, tuples, f"{doc['id']} · {doc['metadata']['article']} › {doc['metadata']['section']} · {len(doc_tuples)} tuple(s), {marked} naming the answer")
        if not hit_docs:
            lines += ["- no gold passage names the answer (string match)", ""]

        # condition hop: per gold article, the passages sharing most question keywords
        # (question words minus stopwords, the answer and that article's own title)
        answer_words = keywords(" ".join(gold))
        lines += ["**Condition hop** (passages ranked by shared question keywords; answer passages left out):", ""]
        for article in gold_articles:
            query_words = keywords(question.q, answer_words | keywords(article))
            ranked = sorted(((len(keywords(d["text"]) & query_words), d) for d in gold_docs
                             if title(d["metadata"]["article"]) == article and d not in hit_docs), key=lambda x: -x[0])
            ranked = [(s, d) for s, d in ranked if s][:HOP_PASSAGES]
            lines += [f"*{article}* · keywords: {', '.join(sorted(query_words)) or 'none'}", ""]
            if not ranked:
                lines += ["- no passage shares a keyword", ""]
            for score, doc in ranked:
                doc_tuples = by_doc.get(doc["id"], [])
                lines += passage(doc, doc_tuples, tuples, f"{doc['id']} · {doc['metadata']['section']} · {score} keyword(s) · {len(doc_tuples)} tuple(s)")

        rating = ratings.get(str(question.id), {})
        lines += [*[f"- {f}: {rating.get(f, '')}".rstrip() for f in RATING], "", "---", ""]

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"{len(ids)} questions: {ids}")

if __name__ == "__main__":
    main()