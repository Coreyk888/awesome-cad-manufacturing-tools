"""Check publisher links and distinguish removal from blocked or temporary access."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urldefrag
from urllib.request import Request, urlopen

from catalog import load_catalog


def urls(catalog):
    return sorted({urldefrag(link).url for item in catalog
                   for link in (item["url"], *item["official_sources"].split())})


def inspect(url):
    request = Request(url, headers={"User-Agent": "CAD-Manufacturing-Catalog-Link-Check/1.0"})
    try:
        with urlopen(request, timeout=12) as response:
            return {"url": url, "final_url": response.url, "http": response.status, "status": "reachable"}
    except HTTPError as error:
        response = {"url": url, "final_url": error.url, "http": error.code}
        if error.code in (404, 410):
            response["status"] = "missing"
        elif error.code in (401, 403, 429, 451):
            response["status"] = "restricted"
        else:
            response["status"] = "inconclusive"
        return response
    except (URLError, TimeoutError, OSError) as error:
        return {"url": url, "status": "inconclusive", "reason": str(error)}


def check(url):
    first = inspect(url)
    if first["status"] != "missing":
        return first
    retry = inspect(url)
    if retry["status"] == "missing":
        retry["confirmed_missing"] = True
    return retry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="Write the detailed report")
    args = parser.parse_args()
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(check, urls(load_catalog())))
    tally = dict(Counter(row["status"] for row in results))
    for row in results:
        if row["status"] != "reachable":
            print(f"{row['status']} {row.get('http', '')} {row['url']}")
    print(json.dumps(tally, sort_keys=True))
    if args.json:
        args.json.write_text(json.dumps({"summary": tally, "links": results}, indent=2) + "\n", encoding="utf-8")
    if tally.get("inconclusive") or tally.get("restricted"):
        print("Some publishers need a manual check.", file=sys.stderr)
    return 1 if tally.get("missing") else 0


if __name__ == "__main__":
    sys.exit(main())
