import asyncio

from config.logger import logger
from services.csv_service import CSVService
from services.geocoding_service import GeocodingService
from services.weather_service import WeatherService


async def refetch_data():

    confirm = input(
        "\n⚠ This will re-fetch all weather data.\nContinue? (y/n): "
    ).lower()

    if confirm != "y":
        print("\n❌ Re-fetch cancelled.\n")
        return

    logger.info("Starting re-fetch...")

    cities_df = CSVService.read_cities("data/cities.csv")

    geo_service = GeocodingService()

    geo_tasks = [
        geo_service.fetch(city)
        for city in cities_df["city"]
    ]

    city_objects = await asyncio.gather(*geo_tasks)

    weather_service = WeatherService()

    weather_data = []

    for city in city_objects:
        weather_data.append(
            await weather_service.fetch(city)
        )

    CSVService.save_current_weather(
        weather_data,
        city_objects,
        "data/current_weather.csv"
    )

    CSVService.save_forecast(
        weather_data,
        city_objects,
        "data/forecast_weather.csv"
    )

    logger.info("Re-fetch completed.")

    print("\n✅ Weather data updated successfully.\n")