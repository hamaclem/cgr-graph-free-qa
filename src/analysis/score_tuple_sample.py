import re

TUPLE_SAMPLE_PATH = "analysis/tuple_sample.md"

def report(label, k, n):
    print(f"{label}: {k}/{n} = {100 * k / n:.0f}%")

def main():
    text = open(TUPLE_SAMPLE_PATH, encoding="utf-8").read()
    fact = [v.lower() for v in re.findall(r"^- Fact \(y/n\): *(\w*)", text, re.M)]
    cond = [v.lower() for v in re.findall(r"^- Condition \(ok/missing/wrong\): *(\w*)", text, re.M)]
    atomic = [v.lower() for v in re.findall(r"^- Atomic \(y/n\): *(\w*)", text, re.M)]
    n = len(fact)

    print(f"unrated: {sum(not v for v in fact + cond + atomic)} fields")
    report("Fact correct", fact.count("y"), n)
    report("Fact correct and conditions ok", sum(f == "y" and c == "ok" for f, c in zip(fact, cond)), n)
    report("Atomic", atomic.count("y"), n)

if __name__ == "__main__":
    main()