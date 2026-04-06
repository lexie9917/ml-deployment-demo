from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

PROC = Path("data/processed")
LOGS = Path("logs"); LOGS.mkdir(parents=True, exist_ok=True)

def main(model: str = "logreg"):
    data = PROC / "books_clean.csv"
    if not data.exists():
        raise SystemExit("data/processed/books_clean.csv not found. Run clean step first.")
    df = pd.read_csv(data)
    if "title" not in df or "label" not in df:
        raise SystemExit("books_clean.csv needs columns: title, label")

    print(f"Loaded {len(df)} rows for classification")

    X_train, X_test, y_train, y_test = train_test_split(
        df["title"], df["label"], test_size=0.2, random_state=42, stratify=df["label"]
    )

    vec = TfidfVectorizer()
    X_train_vec = vec.fit_transform(X_train)
    X_test_vec = vec.transform(X_test)

    clf = MultinomialNB() if model == "nb" else LogisticRegression(max_iter=1000)
    clf.fit(X_train_vec, y_train)
    y_pred = clf.predict(X_test_vec)

    acc = accuracy_score(y_test, y_pred)
    print(f"Accuracy: {acc:.3f}\n")
    print("Classification Report:")
    print(classification_report(y_test, y_pred))

    pd.DataFrame([{"model": model, "accuracy": acc}]).to_csv(LOGS / "metrics.csv", index=False)
    print(f"\nMetrics saved to {LOGS/'metrics.csv'}")

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=["logreg","nb"], default="logreg")
    args = ap.parse_args()
    main(model=args.model)
