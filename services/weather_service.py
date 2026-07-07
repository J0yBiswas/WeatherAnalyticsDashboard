import httpx

from config.logger import logger
from models.schemas import WeatherResponse
from services.base_service import BaseWeatherService


class WeatherService(BaseWeatherService):

    BASE_URL = "https://api.open-meteo.com/v1/forecast"

    async def fetch(self, city):

        params = {
            "latitude": city.latitude,
            "longitude": city.longitude,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m,pressure_msl",
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,weather_code",
            "timezone": city.timezone,
            "forecast_days": 7,
        }

        async with httpx.AsyncClient(timeout=20) as client:

            response = await client.get(
                self.BASE_URL,
                params=params
            )

            response.raise_for_status()

            data = WeatherResponse.model_validate(
                response.json()
            )

            logger.debug(
                f"Weather received for {city.name}"
            )

            return data