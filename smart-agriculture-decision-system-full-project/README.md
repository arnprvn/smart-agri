# Smart Agriculture Decision Support System

Full-stack project source (React + FastAPI + ML-ready Python + MySQL).

## Features included
- Crop recommendation: trainable scikit-learn pipeline; requires a labeled crop dataset.
- Soil analysis: validates and summarizes NPK, pH and moisture inputs.
- Weather analysis: Open-Meteo geocoding + current weather (no API key required).
- Fertilizer recommendation: transparent rule-based nutrient guidance; verify with local soil testing/agronomy advice.
- Plant disease detection: TensorFlow training/inference pipeline; requires a labeled leaf-image dataset.
- Market price prediction: trainable time-series regression pipeline; requires real historical mandi/market prices.
- React dashboard and forms connected to FastAPI.
- MySQL schema and SQLAlchemy connection configuration.

## Important data and model caveat
This repository contains the complete application code and training pipelines, but it does NOT bundle verified agricultural datasets or pre-trained model weights. Do not treat predictions as agronomic advice until you add suitable, licensed, locally relevant datasets, train models, and validate them with domain experts. Market forecasts are estimates, not guaranteed prices. Disease detection can be wrong; consult an agricultural extension officer.

## Requirements
- Python 3.11 or 3.12
- Node.js LTS
- MySQL Server 8.x
- Optional: NVIDIA GPU/CUDA for faster TensorFlow training

## Setup

### 1) Database
Create a MySQL database and tables:
```sql
SOURCE database/schema.sql;
```
Run this inside MySQL Workbench after connecting, or execute:
```powershell
mysql -u root -p < database/schema.sql
```

### 2) Backend (PowerShell)
```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit `backend/.env` and set `DATABASE_URL` with your MySQL password.

Start API:
```powershell
uvicorn app.main:app --reload
```
API: http://127.0.0.1:8000
Swagger docs: http://127.0.0.1:8000/docs

### 3) Frontend (second terminal)
```powershell
cd frontend
npm install
npm run dev
```
Frontend: http://localhost:5173

### 4) Train crop model
Obtain a crop recommendation CSV from a trusted source. Expected columns:
`N, P, K, temperature, humidity, ph, rainfall, label`
Place it at `backend/datasets/crop_recommendation.csv`.
Then from `backend` with venv active:
```powershell
python -m app.ml.crop.train
```
The model is saved to `backend/trained_models/crop_model.joblib`.

### 5) Train plant disease model
Arrange a properly licensed dataset into:
```text
backend/datasets/plant_disease/
  train/
    class_name_1/*.jpg
    class_name_2/*.jpg
  validation/
    class_name_1/*.jpg
    class_name_2/*.jpg
```
Install optional dependency:
```powershell
pip install tensorflow
```
Then:
```powershell
python -m app.ml.disease.train
```
Model and class names are saved under `backend/trained_models/`.

### 6) Train market-price model
Prepare `backend/datasets/market_prices.csv` with columns:
`date,crop,market,price_per_quintal`
Then:
```powershell
python -m app.ml.market.train
```
Model artifacts saved to `backend/trained_models/`.

## API endpoints
- `GET /` API status
- `GET /api/health`
- `GET /api/modules`
- `POST /api/soil/analyze`
- `POST /api/crop/recommend`
- `POST /api/fertilizer/recommend`
- `GET /api/weather/current?city=Coimbatore`
- `POST /api/disease/predict` (requires trained TensorFlow model)
- `POST /api/market/predict` (requires trained market model)

## Security / production checklist
- Replace `SECRET_KEY`; use environment variables/secrets manager.
- Add authentication, authorization, rate limiting, HTTPS, upload limits, malware scanning and audit logs before public deployment.
- Restrict CORS to deployed frontend origin.
- Validate dataset provenance, licensing, geography, units and freshness.
- Use time-based validation for market forecasts and external holdout data for ML models.
