from pathlib import Path
import pandas as pd
from sklearn.preprocessing import StandardScaler
import joblib

PROC = Path("data/processed"); PROC.mkdir(parents=True, exist_ok=True)
MODELS = Path("models"); MODELS.mkdir(parents=True, exist_ok=True)

def main():
    df = pd.read_csv(PROC / "books_raw.csv")
    rating_map = {"One":1,"Two":2,"Three":3,"Four":4,"Five":5}
    df["rating_num"] = df["rating"].map(rating_map).fillna(0)

    X = df[["price","rating_num"]]
    scaler = StandardScaler()
    Xs = scaler.fit_transform(X)
    out = pd.DataFrame(Xs, columns=["price_scaled","rating_scaled"])
    out.to_csv(PROC / "features_scaled.csv", index=False)

    joblib.dump(scaler, MODELS / "scaler.joblib")
    print("Saved -> data/processed/features_scaled.csv and models/scaler.joblib")

if __name__ == "__main__":
    main()
