from pathlib import Path
import pandas as pd

PROC = Path("data/processed")

def main():
    df = pd.read_csv(PROC / "books_raw.csv")
    print("Rows:", len(df))
    print("\nDescribe (numeric):")
    num = df.select_dtypes(include="number")
    print(num.describe())
    print("\nRating counts:")
    print(df["rating"].value_counts())

if __name__ == "__main__":
    main()
