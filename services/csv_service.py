import pandas as pd

from config.logger import logger


class CSVService:

    @staticmethod
    def read_cities(file_path: str):

        logger.info("Reading cities from CSV...")

        df = pd.read_csv(file_path)

        logger.info(f"Loaded {len(df)} cities.")

        return df

    @staticmethod
    def save_current_weather(weather_data, city_objects, filename):

        rows = []

        for city, item in zip(city_objects, weather_data):

            rows.append({
                "city": city.name,
                "country": city.country,
                "temperature": item.current.temperature_2m,
                "feels_like": item.current.apparent_temperature,
                "humidity": item.current.relative_humidity_2m,
                "wind_speed": item.current.wind_speed_10m,
                "pressure": item.current.pressure_msl,
                "weather_code": item.current.weather_code
            })

        df = pd.DataFrame(rows)
        df.to_csv(filename, index=False)

        logger.info(f"Saved current weather to {filename}")

    @staticmethod
    def save_forecast(weather_data, city_objects, filename):

        rows = []

        for city, item in zip(city_objects, weather_data):

            for i in range(7):

                rows.append({
                    "city": city.name,
                    "country": city.country,
                    "date": item.daily.time[i],
                    "max_temp": item.daily.temperature_2m_max[i],
                    "min_temp": item.daily.temperature_2m_min[i],
                    "precipitation": item.daily.precipitation_sum[i],
                    "wind_speed": item.daily.wind_speed_10m_max[i],
                    "weather_code": item.daily.weather_code[i]
                })

        df = pd.DataFrame(rows)
        df.to_csv(filename, index=False)

        logger.info(f"Saved forecast weather to {filename}")

    @staticmethod
    def load_current_weather(filename):

        logger.info(f"Loading {filename}")

        df = pd.read_csv(filename)

        logger.info(f"Loaded {len(df)} weather records")

        return df

    @staticmethod
    def load_forecast_weather(filename):

        logger.info(f"Loading {filename}")

        df = pd.read_csv(filename)

        logger.info(f"Loaded {len(df)} forecast records")

        return df