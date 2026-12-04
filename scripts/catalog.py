"""Render the resource catalog in stable category and source order."""
import argparse
from collections import defaultdict
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
METADATA_COLUMNS = {
    "supported_formats": "Supported formats",
    "primary_use_case": "Primary use case",
    "platform": "Platform",
    "browser_local": "Browser-local processing",
    "free_availability": "Free availability",
    "license": "License",
    "last_verified": "Last verified date",
}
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


def metadata_table():
    labels = ["Resource", *METADATA_COLUMNS.values(), "Official sources"]
    table = ["# Resource metadata", "",
             "Formats are representative. Vendor and project terms can vary by edition or component.",
             "See the [editorial policy](editorial-policy.md) for field definitions.", "",
             "| " + " | ".join(labels) + " |",
             "| " + " | ".join("---" for _ in labels) + " |"]
    for item in load_catalog():
        sources = [
            f"[{index}]({url})" for index, url in enumerate(item["official_sources"].split(), 1)
        ]
        details = [item[key].replace("|", r"\|") for key in METADATA_COLUMNS]
        values = [f'[{item["name"]}]({item["url"]})', *details, ", ".join(sources)]
        table.append("| " + " | ".join(values) + " |")
    return "\n".join(table) + "\n"


def save_or_check(path, result, check):
    if check and (not path.exists() or path.read_text(encoding="utf-8") != result):
        raise SystemExit(f"Run python scripts/catalog.py to regenerate {path.relative_to(ROOT)}.")
    if not check:
        path.write_text(result, encoding="utf-8")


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
    save_or_check(readme, result, args.check)
    save_or_check(ROOT / "docs/resource-metadata.md", metadata_table(), args.check)


if __name__ == "__main__":
    main()
