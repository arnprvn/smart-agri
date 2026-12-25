from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import httpx
from app.schemas import SoilInput, CropInput, FertilizerInput, MarketInput
from app.services.soil import analyze_soil
from app.services.fertilizer import recommend_fertilizer
from app.ml.crop.predict import predict_crop
from app.ml.disease.predict import predict_disease
from app.ml.market.predict import predict_market
from app.config import UPLOAD_DIR, MAX_UPLOAD_MB

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "healthy"}

@router.get("/modules")
def modules():
    return {"modules": [
        "crop_recommendation", "soil_analysis", "weather_analysis",
        "fertilizer_recommendation", "plant_disease_detection", "market_price_prediction"
    ]}

@router.post("/soil/analyze")
def soil(payload: SoilInput):
    return analyze_soil(payload.model_dump())

@router.post("/crop/recommend")
def crop(payload: CropInput):
    return predict_crop(payload.model_dump())

@router.post("/fertilizer/recommend")
def fertilizer(payload: FertilizerInput):
    return recommend_fertilizer(payload.model_dump())

@router.get("/weather/current")
async def weather(city: str):
    if len(city.strip()) < 2:
        raise HTTPException(status_code=400, detail="Enter a valid city name.")
    async with httpx.AsyncClient(timeout=15) as client:
        geo = await client.get("https://geocoding-api.open-meteo.com/v1/search",
                               params={"name": city, "count": 1, "language": "en", "format": "json"})
        geo.raise_for_status()
        results = geo.json().get("results", [])
        if not results:
            raise HTTPException(status_code=404, detail="City not found.")
        place = results[0]
        response = await client.get("https://api.open-meteo.com/v1/forecast",
            params={"latitude": place["latitude"], "longitude": place["longitude"],
                    "current": "temperature_2m,relative_humidity_2m,precipitation",
                    "timezone": "auto"})
        response.raise_for_status()
        return {"location": place.get("name"), "country": place.get("country"),
                "current": response.json().get("current"), "provider": "Open-Meteo"}

@router.post("/disease/predict")
async def disease(file: UploadFile = File(...)):
    allowed = {"image/jpeg", "image/png", "image/webp"}
    if file.content_type not in allowed:
        raise HTTPException(status_code=415, detail="Upload a JPG, PNG or WEBP image.")
    content = await file.read()
    if len(content) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(status_code=413, detail=f"Image exceeds {MAX_UPLOAD_MB} MB.")
    try:
        from PIL import Image
        import io
        Image.open(io.BytesIO(content)).verify()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image file.")
    Path(UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
    path = Path(UPLOAD_DIR) / f"leaf_upload{Path(file.filename or 'leaf.jpg').suffix.lower()}"
    path.write_bytes(content)
    return predict_disease(str(path))

@router.post("/market/predict")
def market(payload: MarketInput):
    return predict_market(payload.model_dump())
