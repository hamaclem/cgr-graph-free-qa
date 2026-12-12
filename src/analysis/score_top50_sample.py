import re

TOP50_SAMPLE_PATH = "analysis/top50_sample.md"
VERDICTS = ["yes", "partial", "no"]

def field(text, name):
    return [v.strip().lower() for v in re.findall(rf"^- {re.escape(name)}: *(.*)$", text, re.M)]

def tally(label, rated):
    n = sum(1 for v in rated if v)
    print(f"{label} (rated {n}, unrated {len(rated) - n})")
    for verdict in VERDICTS:
        k = rated.count(verdict)
        print(f"  {verdict}: {k}/{n} = {100 * k / n:.0f}%" if n else f"  {verdict}: 0/0")
    other = [v for v in rated if v and v not in VERDICTS]
    if other:
        print(f"  not a verdict: {other}")

def main():
    text = open(TOP50_SAMPLE_PATH, encoding="utf-8").read()
    oracle = field(text, "Oracle evidence sufficient (yes/no/partial)")
    top50 = field(text, "Top-50 evidence sufficient (yes/no/partial)")
    ranks = field(text, "Relevant tuple rank(s)")

    tally("Oracle evidence", oracle)
    tally("Top-50 evidence", top50)

    pairs = [(o, t) for o, t in zip(oracle, top50) if o in VERDICTS and t in VERDICTS]
    lost = [(o, t) for o, t in pairs if VERDICTS.index(t) > VERDICTS.index(o)]
    print(f"top 50 worse than oracle: {len(lost)}/{len(pairs)} {lost if lost else ''}")

    first = sorted(int(m.group()) for r, t in zip(ranks, top50) if t in ("yes", "partial") and (m := re.match(r"\d+", r)))
    if first:
        print(f"first relevant rank (yes/partial): {first} · median {first[len(first) // 2]} · top 10: {sum(r <= 10 for r in first)}/{len(first)}")

if __name__ == "__main__":
    main()