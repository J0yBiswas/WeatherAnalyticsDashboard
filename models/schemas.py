from pydantic import BaseModel
from typing import List, Optional


# -----------------------------
# Geocoding API Models
# -----------------------------

class GeoResult(BaseModel):
    name: str
    latitude: float
    longitude: float
    country: str
    timezone: str


class GeoResponse(BaseModel):
    results: Optional[List[GeoResult]] = None


# -----------------------------
# Current Weather Model
# -----------------------------

class CurrentWeatherData(BaseModel):
    temperature_2m: float
    relative_humidity_2m: int
    apparent_temperature: float
    weather_code: int
    wind_speed_10m: float
    pressure_msl: float


# -----------------------------
# Daily Forecast Model
# -----------------------------

class DailyWeatherData(BaseModel):
    time: List[str]
    temperature_2m_max: List[float]
    temperature_2m_min: List[float]
    precipitation_sum: List[float]
    wind_speed_10m_max: List[float]
    weather_code: List[int]


# -----------------------------
# Complete Weather Response
# -----------------------------

class WeatherResponse(BaseModel):
    latitude: float
    longitude: float
    timezone: str
    current: CurrentWeatherData
    daily: DailyWeatherData