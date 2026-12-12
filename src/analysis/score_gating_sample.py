import re

GATING_SAMPLE_PATH = "analysis/gating_sample.md"

def report(label, k, n):
    print(f"{label}: {k}/{n} = {100 * k / n:.0f}%" if n else f"{label}: 0/0")

def main():
    text = open(GATING_SAMPLE_PATH, encoding="utf-8").read()
    model = re.findall(r"^\*\*Model verdict:\*\* *(\w+)", text, re.M)
    gold = [v.lower() for v in re.findall(r"^- Correct verdict \(true/false/null\): *(\w*)", text, re.M)]
    pairs = [(m, g) for m, g in zip(model, gold) if g]

    print(f"unrated: {len(model) - len(pairs)}")
    for value in ["false", "true", "null"]:
        rated = [g for m, g in pairs if m == value]
        report(f"  model said {value}", rated.count(value), len(rated))
    report("Wrongly dropped (false, should not be)", sum(m == "false" and g != "false" for m, g in pairs), sum(m == "false" for m, _ in pairs))
    report("Missed drops (should be false)", sum(m != "false" and g == "false" for m, g in pairs), sum(m != "false" for m, _ in pairs))

if __name__ == "__main__":
    main()