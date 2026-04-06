import argparse
import logging
import time
from datetime import datetime
from pathlib import Path
import requests
from typing import Dict, Iterable

GENRES: Dict[str, str] = {
    "mystery":  "http://books.toscrape.com/catalogue/category/books/mystery_3/index.html",
    "poetry":   "http://books.toscrape.com/catalogue/category/books/poetry_23/index.html",
    "science":  "http://books.toscrape.com/catalogue/category/books/science_22/index.html",
}

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "RS-Week5-Student/1.0 (for learning only)"}

def fetch_and_save(url: str, label: str, outdir: Path = RAW_DIR) -> Path:
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_path = outdir / f"{label}--{ts}.html"
    resp = requests.get(url, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    out_path.write_bytes(resp.content)
    logging.info("Saved %s HTML -> %s", label, out_path.as_posix())
    return out_path

def fetch_many(pairs: Iterable[tuple[str, str]], delay: float = 0.2):
    for label, url in pairs:
        try:
            fetch_and_save(url, label)
            time.sleep(delay)
        except requests.RequestException as e:
            logging.error("Failed to fetch %s (%s): %s", label, url, e)

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Fetch HTML pages and save to data/raw/ with timestamped filenames.")
    p.add_argument("--url", help="Single URL to fetch (overrides genres).")
    p.add_argument("--output", help="Custom filename (saved under data/raw/).")
    p.add_argument("--label", default="page", help="Label when --url is provided.")
    p.add_argument("--all", action="store_true", help="Fetch all preset genres.")
    p.add_argument("--genres", help="Comma-separated labels to fetch, e.g. 'poetry,science'.")
    p.add_argument("--logfile", default="fetch.log", help="Log file path (default: fetch.log)")
    return p

def setup_logging(logfile: str):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[logging.StreamHandler(), logging.FileHandler(logfile, encoding="utf-8")],
    )

def main():
    parser = build_parser()
    args = parser.parse_args()
    setup_logging(args.logfile)

    if args.url:
        # If custom output provided, save exactly to that filename under data/raw/
        if args.output:
            out_path = RAW_DIR / args.output
            resp = requests.get(args.url, headers=HEADERS, timeout=20)
            resp.raise_for_status()
            out_path.write_bytes(resp.content)
            logging.info("Saved (single) -> %s", out_path.as_posix())
        else:
            fetch_and_save(args.url, args.label)
        return

    if args.all:
        fetch_many(GENRES.items())
        return

    if args.genres:
        labels = [x.strip() for x in args.genres.split(",") if x.strip()]
        unknown = [lb for lb in labels if lb not in GENRES]
        if unknown:
            logging.warning("Unknown labels ignored: %s", ", ".join(unknown))
        pairs = [(lb, GENRES[lb]) for lb in labels if lb in GENRES]
        fetch_many(pairs)
        return

    logging.info("No args given; defaulting to --all preset genres.")
    fetch_many(GENRES.items())

if __name__ == "__main__":
    main()
