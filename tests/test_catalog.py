from collections import Counter
import subprocess
import sys
import unittest
from urllib.parse import urlsplit

from scripts.catalog import load_catalog, ROOT


class Catalog(unittest.TestCase):
    def test_unique_valid_links(self):
        entries = load_catalog()
        urls = [entry["url"].rstrip("/").lower() for entry in entries]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertEqual(sum(urlsplit(url).hostname == "onlinecadtools.com" for url in urls), 1)
        self.assertTrue(all(urlsplit(url).scheme == "https" and urlsplit(url).hostname for url in urls))

    def test_categories_and_content(self):
        entries = load_catalog()
        self.assertGreaterEqual(len(entries), 40)
        self.assertTrue(all(8 < len(entry["description"]) < 180 for entry in entries))
        self.assertTrue(all(count >= 3 for count in Counter(entry["category"] for entry in entries).values()))

    def test_readme_matches_catalog(self):
        subprocess.run([sys.executable, "scripts/catalog.py", "--check"], cwd=ROOT, check=True)
