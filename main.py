import asyncio
from analysis.summary import show_summary
from services.csv_service import CSVService

from menu import show_menu
from config.logger import logger
from services.csv_service import CSVService
from services.geocoding_service import GeocodingService
from services.weather_service import WeatherService


async def main():

    logger.info("Application started")

    # Read cities
    cities_df = CSVService.read_cities("data/cities.csv")

    # ----------------------------
    # Geocoding
    # ----------------------------
    geo_service = GeocodingService()

    logger.info("Starting geocoding...")

    geo_tasks = [
        geo_service.fetch(city)
        for city in cities_df["city"]
    ]

    city_objects = await asyncio.gather(*geo_tasks)

    logger.info("Geocoding completed.")

    # ----------------------------
    # Weather
    # ----------------------------
    weather_service = WeatherService()

    logger.info("Fetching weather...")

    weather_data = []

    # Sequential fetch (temporary)
    for city in city_objects:
        data = await weather_service.fetch(city)
        weather_data.append(data)

    logger.info("Weather fetching completed.")

    # ----------------------------
    # Save CSV
    # ----------------------------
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

    logger.info("Weather data saved successfully.")

    # ----------------------------
    # Show Menu
    # ----------------------------
    show_menu()


if __name__ == "__main__":
    asyncio.run(main())