import httpx

from config.logger import logger
from models.schemas import GeoResponse
from services.base_service import BaseWeatherService


class GeocodingService(BaseWeatherService):

    BASE_URL = "https://geocoding-api.open-meteo.com/v1/search"

    async def fetch(self, city: str):

        params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json",
        }

        async with httpx.AsyncClient(timeout=20) as client:

            response = await client.get(self.BASE_URL, params=params)

            response.raise_for_status()

            data = GeoResponse.model_validate(response.json())

            if not data.results:
                raise ValueError(f"{city} not found.")

            result = data.results[0]

            logger.debug(
                f"{city} -> ({result.latitude}, {result.longitude})"
            )

            return result