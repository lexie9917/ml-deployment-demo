from pathlib import Path
import pandas as pd
from bs4 import BeautifulSoup

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")
PROC_DIR.mkdir(parents=True, exist_ok=True)

def parse_file(path: Path) -> list[dict]:
    # label 来自文件名前缀，例如 mystery--20250928-120000.html
    label = path.name.split("--")[0]
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    rows = []
    for prod in soup.select("article.product_pod"):
        title = prod.h3.a.get("title", "").strip()
        price_text = prod.select_one(".price_color").text.strip().lstrip("£")
        try:
            price = float(price_text)
        except ValueError:
            price = None
        rating_classes = prod.p.get("class", [])  # e.g. ['star-rating','Three']
        rating = rating_classes[1] if len(rating_classes) > 1 else "Unknown"
        availability = prod.select_one(".availability").text.strip()
        rows.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability,
            "label": label
        })
    return rows

def main():
    files = sorted(RAW_DIR.glob("*.html"))
    if not files:
        raise SystemExit("No HTML in data/raw. Run fetch step first.")
    all_rows = []
    for f in files:
        all_rows.extend(parse_file(f))
    df = pd.DataFrame(all_rows)
    out = PROC_DIR / "books_raw.csv"
    df.to_csv(out, index=False)
    print(f"Saved CSV -> {out} | rows={len(df)} | cols={list(df.columns)}")

if __name__ == "__main__":
    main()
