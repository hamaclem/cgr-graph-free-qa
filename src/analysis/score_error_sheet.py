import re

ERROR_SHEET_PATH = "analysis/error_sheet.md"
CATEGORIES = ["retrieval", "extraction", "wrong condition", "generation", "evaluation error", "undetermined"]

def report(label, values):
    n = sum(1 for v in values if v)
    print(f"{label} (n = {n}):")
    for category in CATEGORIES:
        k = values.count(category)
        print(f"  {category}: {k}/{n} = {100 * k / n:.0f}%" if n else f"  {category}: 0/0")
    other = [v for v in values if v and v not in CATEGORIES]
    if other:
        print(f"  not a category: {other}")

def main():
    text = open(ERROR_SHEET_PATH, encoding="utf-8").read()
    primary = [c.strip().lower() for c in re.findall(r"^- Category \(.*?\): *(.*)$", text, re.M)]
    secondary = [c.strip().lower() for c in re.findall(r"^- Secondary category \(optional\): *(.*)$", text, re.M)]

    print(f"unrated: {sum(1 for c in primary if not c)}")
    report("Primary", primary)
    report("Secondary", secondary)

if __name__ == "__main__":
    main()