from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import joblib

PROC = Path("data/processed"); MODELS = Path("models")

def main():
    X = pd.read_csv(PROC / "features_scaled.csv")
    raw = pd.read_csv(PROC / "books_raw.csv")
    y = (raw["price"] > raw["price"].median()).astype(int)

    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42)
    clf = LogisticRegression(max_iter=1000)
    clf.fit(X_tr, y_tr)
    y_pred = clf.predict(X_te)
    print(classification_report(y_te, y_pred))
    joblib.dump(clf, MODELS / "clf_logreg.joblib")
    print("Saved -> models/clf_logreg.joblib")

if __name__ == "__main__":
    main()
