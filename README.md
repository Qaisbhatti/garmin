# Garmin

Garmin product catalogue.

## What this is

Python scraper that collects structured data from **Garmin**. Pages are fetched, parsed, and written to a JSON/CSV dataset.

## Script

- `product_request.py` — entry point.

Run:

```bash
python product_request.py
```

You may need to `pip install` the libraries the script imports (requests / httpx / playwright / selenium / pandas / beautifulsoup4 — see the top of the script).

## Data

- `garmin_raw_data.json` — scraped output (~8.2 MB).

## Status

Personal scraping project. Code is provided as-is.

## Notes

- This project was written for educational purposes.
- Respect the target site's `robots.txt` and terms of service before re-running.
