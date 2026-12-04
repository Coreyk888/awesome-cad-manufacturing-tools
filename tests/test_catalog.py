from collections import Counter
from datetime import date
import subprocess
import sys
import unittest
from urllib.parse import urlsplit

from scripts.catalog import load_catalog, METADATA_COLUMNS, ROOT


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

    def test_official_metadata_is_valid(self):
        for entry in load_catalog():
            with self.subTest(resource=entry["name"]):
                for field in METADATA_COLUMNS:
                    self.assertTrue(entry[field].strip())
                self.assertLessEqual(date.fromisoformat(entry["last_verified"]), date.today())
                self.assertIn(entry["browser_local"].split(",")[0],
                              {"Yes", "No", "Not applicable", "Not documented"})
                sources = entry["official_sources"].split()
                self.assertIn(entry["url"], sources)
                self.assertEqual(len(sources), len(set(sources)))
                for source in sources:
                    url = urlsplit(source)
                    self.assertEqual(url.scheme, "https")
                    self.assertTrue(url.hostname)
                    self.assertFalse(url.username or url.password)

    def test_readme_matches_catalog(self):
        subprocess.run([sys.executable, "scripts/catalog.py", "--check"], cwd=ROOT, check=True)
