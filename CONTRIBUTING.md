# Contributing

Propose an entry by editing resources.tsv and regenerating the README with `python scripts/catalog.py`. Link to a primary source and describe the exact CAD or manufacturing task in one sentence. Search for an existing entry first. Confirm any capability, licensing, or pricing claim against the publisher's own documentation.

Disclose any affiliation. Open-source and proprietary resources may be considered under the same [criteria](docs/editorial-policy.md). Please include a description of what you manually checked and run `python -m unittest discover -s tests -v`.

Add the product's metadata and official source URLs to the same TSV row. Use a verification date only when you read the relevant documentation. Regenerate both views with `python scripts/catalog.py`, run `python -m unittest discover -s tests -v`, and check publisher URLs with `python scripts/check_links.py`.
