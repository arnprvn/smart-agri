from pathlib import Path
import json
from fastapi import HTTPException

ROOT = Path(__file__).resolve().parents[3]
MODEL = ROOT / "trained_models" / "plant_disease.keras"
CLASSES = ROOT / "trained_models" / "plant_disease_classes.json"

def predict_disease(image_path: str) -> dict:
    if not MODEL.exists() or not CLASSES.exists():
        raise HTTPException(status_code=503, detail="Disease model is not trained. Install TensorFlow, add a labeled image dataset, then run python -m app.ml.disease.train")
    try:
        import tensorflow as tf
        import numpy as np
        classes = json.loads(CLASSES.read_text(encoding="utf-8"))
        image = tf.keras.utils.load_img(image_path, target_size=(224, 224))
        arr = tf.keras.utils.img_to_array(image)[None, ...]
        model = tf.keras.models.load_model(MODEL)
        probs = model.predict(arr, verbose=0)[0]
        idx = int(np.argmax(probs))
        return {"predicted_class": classes[idx], "confidence": round(float(probs[idx]), 4),
                "warning": "Automated screening only. Confirm diagnosis with an agricultural expert."}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Disease inference failed: {exc}")
