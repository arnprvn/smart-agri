from pathlib import Path
import joblib
from fastapi import HTTPException

MODEL = Path(__file__).resolve().parents[3] / "trained_models" / "crop_model.joblib"

def predict_crop(data: dict) -> dict:
    if not MODEL.exists():
        raise HTTPException(status_code=503, detail="Crop model is not trained. Add the documented dataset and run: python -m app.ml.crop.train")
    bundle = joblib.load(MODEL)
    features = bundle["features"]
    row = [[data[k.lower()] if k != "N" else data["nitrogen"] for k in features]]
    # Map the training feature names to request keys explicitly.
    values = {
        "N": data["nitrogen"], "P": data["phosphorus"], "K": data["potassium"],
        "temperature": data["temperature"], "humidity": data["humidity"],
        "ph": data["ph"], "rainfall": data["rainfall"]
    }
    import pandas as pd
    X = pd.DataFrame([[values[k] for k in features]], columns=features)
    model = bundle["model"]
    prediction = str(model.predict(X)[0])
    probabilities = model.predict_proba(X)[0]
    confidence = float(max(probabilities))
    return {"recommended_crop": prediction, "model_confidence": round(confidence, 4),
            "model_version": bundle.get("version"), "warning": "Model confidence is not a guarantee of crop suitability. Validate with local agronomic guidance."}
