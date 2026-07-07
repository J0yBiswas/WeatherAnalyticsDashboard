from dataclasses import dataclass
from typing import List


@dataclass
class City:
    name: str
    country: str
    latitude: float
    longitude: float
    timezone: str


@dataclass
class CurrentWeather:
    city: str
    country: str
    temperature: float
    feels_like: float
    humidity: int
    wind_speed: float
    pressure: float
    weather_code: int


@dataclass
class ForecastDay:
    date: str
    max_temp: float
    min_temp: float
    precipitation: float
    wind_speed: float
    weather_code: int