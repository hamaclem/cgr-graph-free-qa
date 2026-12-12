import re

HOP_SAMPLE_PATH = "analysis/hop_sample.md"
FIELDS = {"Answer hop in corpus": ["yes", "partly", "no"],
          "Answer hop extracted": ["yes", "partly", "no"],
          "Condition hop in corpus": ["yes", "partly", "no"],
          "Condition hop extracted": ["yes", "partly", "no"]}

def field(case, name):
    m = re.search(rf"^- {re.escape(name)} \(.*?\): *(.*)$", case, re.M)
    return m.group(1).strip().lower() if m else ""

def main():
    cases = re.split(r"^### ", open(HOP_SAMPLE_PATH, encoding="utf-8").read(), flags=re.M)[1:]
    for name, values in FIELDS.items():
        rated = [field(c, name) for c in cases]
        n = sum(1 for v in rated if v)
        print(f"{name} (rated {n}/{len(cases)}): " + ", ".join(f"{v} {rated.count(v)}" for v in values))
        other = [v for v in rated if v and v not in values]
        if other:
            print(f"  not a value: {other}")
    full = sum(field(c, "Answer hop extracted") == "yes" and field(c, "Condition hop extracted") == "yes" for c in cases)
    print(f"full chain extracted (both hops yes): {full}/{len(cases)}")

if __name__ == "__main__":
    main()