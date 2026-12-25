from pathlib import Path
from datetime import date, timedelta
import joblib
import pandas as pd
from fastapi import HTTPException

MODEL = Path(__file__).resolve().parents[3] / "trained_models" / "market_model.joblib"

def predict_market(data: dict) -> dict:
    if not MODEL.exists():
        raise HTTPException(status_code=503, detail="Market model is not trained. Add historical market_prices.csv and run python -m app.ml.market.train")
    bundle = joblib.load(MODEL)
    target = date.today() + timedelta(days=data["days_ahead"])
    X = pd.DataFrame([{"crop": data["crop"], "market": data["market"],
                       "day_of_year": target.timetuple().tm_yday,
                       "month": target.month, "year": target.year}])
    value = float(bundle["model"].predict(X)[0])
    return {"crop": data["crop"], "market": data["market"],
            "target_date": target.isoformat(), "estimated_price_per_quintal": round(value, 2),
            "training_data_latest_date": bundle.get("last_date"),
            "warning": "Forecast estimate only; market prices are volatile and depend on quality, arrivals, policy and local conditions."}
