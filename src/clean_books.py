from pathlib import Path
import pandas as pd
import sqlite3
import argparse

PROC = Path("data/processed"); PROC.mkdir(parents=True, exist_ok=True)
DB_DIR = Path("data"); DB_DIR.mkdir(parents=True, exist_ok=True)

def main():
    ap = argparse.ArgumentParser(description="Clean books and (optionally) store to SQLite.")
    ap.add_argument("--remove-punct", action="store_true", help="Remove punctuation from title.")
    ap.add_argument("--to-sqlite", action="store_true", help="Also write to data/books.db (table: books_clean)")
    args = ap.parse_args()

    src = PROC / "books_raw.csv"
    if not src.exists():
        raise SystemExit("data/processed/books_raw.csv not found. Run scraping first.")
    df = pd.read_csv(src)

    if "title" not in df or "label" not in df:
        raise SystemExit("Expect columns 'title' and 'label' in books_raw.csv")

    df["title"] = df["title"].astype(str).str.lower().str.strip()
    if args.remove_punct:
        df["title"] = df["title"].str.replace(r"[^\w\s]", "", regex=True)

    clean_csv = PROC / "books_clean.csv"
    df.to_csv(clean_csv, index=False)
    print(f"Saved cleaned CSV -> {clean_csv} | rows={len(df)}")

    if args.to_sqlite:
        db = DB_DIR / "books.db"
        with sqlite3.connect(db) as conn:
            df.to_sql("books_clean", conn, if_exists="replace", index=False)
            print(f"Stored to SQLite -> {db} (table: books_clean)")

if __name__ == "__main__":
    main()
