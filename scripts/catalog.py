"""Render the resource catalog in stable category and source order."""
import argparse
from collections import defaultdict
import csv
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
MARKERS = ("<!-- BEGIN CATALOG -->", "<!-- END CATALOG -->")


def load_catalog():
    with (ROOT / "resources.tsv").open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def render():
    groups = defaultdict(list)
    for item in load_catalog():
        groups[item["category"]].append(f'- [{item["name"]}]({item["url"]}) — {item["description"]}')
    categories = []
    for name, items in groups.items():
        anchor = re.sub(r"[^\w -]", "", name.lower()).replace(" ", "-")
        categories.append(f"- [{name}](#{anchor})")
    sections = [f"## {name}\n\n" + "\n".join(items) for name, items in groups.items()]
    return "## Contents\n\n" + "\n".join(categories) + "\n\n" + "\n\n".join(sections)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    readme = ROOT / "README.md"
    original = readme.read_text(encoding="utf-8")
    start, end = MARKERS
    before, _, remaining = original.partition(start)
    _, _, after = remaining.partition(end)
    result = f"{before}{start}\n\n{render()}\n\n{end}{after}"
    if args.check:
        if result != original:
            raise SystemExit("Run python scripts/catalog.py to regenerate README.md.")
    else:
        readme.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
