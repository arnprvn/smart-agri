from pathlib import Path
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "datasets" / "market_prices.csv"
OUT = ROOT / "trained_models" / "market_model.joblib"

def main():
    if not DATA.exists():
        raise SystemExit(f"Dataset missing: {DATA}. Required columns: date,crop,market,price_per_quintal")
    df = pd.read_csv(DATA, parse_dates=["date"]).dropna()
    required = {"date", "crop", "market", "price_per_quintal"}
    if not required.issubset(df.columns):
        raise SystemExit(f"Missing columns: {sorted(required - set(df.columns))}")
    df = df.sort_values("date")
    df["day_of_year"] = df.date.dt.dayofyear
    df["month"] = df.date.dt.month
    df["year"] = df.date.dt.year
    cutoff = int(len(df) * 0.8)
    train, test = df.iloc[:cutoff], df.iloc[cutoff:]
    if len(train) < 20 or len(test) < 5:
        raise SystemExit("Need more historical observations; provide at least 25 rows, preferably multiple years.")
    features = ["crop", "market", "day_of_year", "month", "year"]
    prep = ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), ["crop", "market"])],
                             remainder="passthrough")
    model = Pipeline([("prep", prep), ("reg", RandomForestRegressor(n_estimators=300, random_state=42))])
    model.fit(train[features], train.price_per_quintal)
    pred = model.predict(test[features])
    print("Chronological holdout MAE:", round(mean_absolute_error(test.price_per_quintal, pred), 2))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": model, "features": features, "version": "1.0",
                 "last_date": str(df.date.max().date())}, OUT)
    print("Saved:", OUT)

if __name__ == "__main__":
    main()
