"""Check that kb/ follows taxonomy/taxonomy.yaml. No API key needed.

Fails (exit 1) if an article is missing required front matter, uses a metadata
value the taxonomy doesn't define, has a `path` that doesn't match its place in
the taxonomy, isn't in the taxonomy, or if a contact driver points to an
article that doesn't exist.
"""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["title", "description", "audience", "product_area", "intent", "path", "last_reviewed"]


def front_matter(text):
    if not text.startswith("---\n"):
        return {}
    end = text.index("\n---\n", 4)
    return yaml.safe_load(text[4:end]) or {}


def main():
    tax = yaml.safe_load((ROOT / "taxonomy/taxonomy.yaml").read_text())
    meta = tax["metadata"]
    expected = {}   # file -> (area id, breadcrumb)
    for area in tax["areas"]:
        for topic in area["topics"]:
            for a in topic["articles"]:
                if a["file"] in expected:
                    print(f"taxonomy lists {a['file']} twice")
                    return 1
                expected[a["file"]] = (area["id"], f"{area['name']} > {topic['name']} > {a['label']}")

    problems = []
    files = sorted(p.relative_to(ROOT / "kb").as_posix() for p in (ROOT / "kb").rglob("*.md"))
    for f in files:
        fm = front_matter((ROOT / "kb" / f).read_text())
        for k in REQUIRED:
            if not fm.get(k):
                problems.append(f"{f}: missing `{k}`")
        if fm.get("audience") and fm["audience"] not in meta["audience"]:
            problems.append(f"{f}: unknown audience `{fm['audience']}`")
        if fm.get("intent") and fm["intent"] not in meta["intent"]:
            problems.append(f"{f}: unknown intent `{fm['intent']}`")
        if f not in expected:
            problems.append(f"{f}: not in taxonomy/taxonomy.yaml")
            continue
        area, crumb = expected[f]
        if fm.get("product_area") != area:
            problems.append(f"{f}: product_area is `{fm.get('product_area')}`, taxonomy says `{area}`")
        if fm.get("path") != crumb:
            problems.append(f"{f}: path is `{fm.get('path')}`, taxonomy says `{crumb}`")
    for f in expected:
        if f not in files:
            problems.append(f"taxonomy lists {f}, but the file doesn't exist")
    for driver, arts in tax["drivers"].items():
        for a in arts:
            if a not in files:
                problems.append(f"driver {driver}: article {a} doesn't exist")

    for p in problems:
        print(p)
    print(f"{len(files)} articles, {len(tax['drivers'])} drivers, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
