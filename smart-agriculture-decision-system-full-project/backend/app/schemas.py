from pydantic import BaseModel, Field
from typing import Optional

class SoilInput(BaseModel):
    nitrogen: float = Field(ge=0, le=500)
    phosphorus: float = Field(ge=0, le=500)
    potassium: float = Field(ge=0, le=500)
    ph: float = Field(ge=0, le=14)
    moisture: Optional[float] = Field(default=None, ge=0, le=100)

class CropInput(SoilInput):
    temperature: float = Field(ge=-10, le=70)
    humidity: float = Field(ge=0, le=100)
    rainfall: float = Field(ge=0, le=5000)

class FertilizerInput(SoilInput):
    crop: str = Field(min_length=2, max_length=80)

class MarketInput(BaseModel):
    crop: str = Field(min_length=2, max_length=80)
    market: str = Field(min_length=2, max_length=100)
    days_ahead: int = Field(default=7, ge=1, le=30)
