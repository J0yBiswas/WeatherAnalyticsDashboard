import os

from config.logger import logger
from services.csv_service import CSVService

from analysis.summary import show_summary
from analysis.comparison import show_temperature_comparison
from analysis.humidity import show_humidity_analysis
from analysis.forecast import show_forecast
from analysis.filter_temperature import filter_temperature
from analysis.export import export_analysis


def show_menu():

    while True:

        print("\n" + "=" * 55)
        print("         Weather Analytics Dashboard")
        print("=" * 55)
        print("1. Summary Table")
        print("2. Temperature Comparison")
        print("3. Humidity Analysis")
        print("4. 7-Day Forecast")
        print("5. Filter Cities by Temperature")
        print("6. Re-fetch Fresh Data")
        print("7. Export Analysis to CSV")
        print("0. Exit")
        print("=" * 55)

        choice = input("Enter your choice (0-7): ").strip()

        logger.info(f"User selected option {choice}")

        if choice == "1":

            try:
                logger.info("Loading current weather data...")

                df = CSVService.load_current_weather(
                    "data/current_weather.csv"
                )

                show_summary(df)

            except Exception as e:
                logger.error(f"Error: {e}")
                print(f"\n❌ Error: {e}\n")

        elif choice == "2":

            try:
                logger.info("Loading current weather data...")

                df = CSVService.load_current_weather(
                    "data/current_weather.csv"
                )

                show_temperature_comparison(df)

            except Exception as e:
                logger.error(f"Error: {e}")
                print(f"\n❌ Error: {e}\n")

        elif choice == "3":

            try:
                logger.info("Loading current weather data...")

                df = CSVService.load_current_weather(
                    "data/current_weather.csv"
                )

                show_humidity_analysis(df)

            except Exception as e:
                logger.error(f"Error: {e}")
                print(f"\n❌ Error: {e}\n")

        elif choice == "4":

            try:
                logger.info("Loading forecast weather data...")

                df = CSVService.load_forecast_weather(
                    "data/forecast_weather.csv"
                )

                show_forecast(df)

            except Exception as e:
                logger.error(f"Error: {e}")
                print(f"\n❌ Error: {e}\n")

        elif choice == "5":

            try:
                logger.info("Loading current weather data...")

                df = CSVService.load_current_weather(
                    "data/current_weather.csv"
                )

                filter_temperature(df)

            except Exception as e:
                logger.error(f"Error: {e}")
                print(f"\n❌ Error: {e}\n")

        elif choice == "6":

            print("\n🔄 Re-fetching fresh weather data...\n")

            os.system("python main.py")

            break

        elif choice == "7":

            try:
                logger.info("Loading current weather data...")

                df = CSVService.load_current_weather(
                    "data/current_weather.csv"
                )

                export_analysis(df)

            except Exception as e:
                logger.error(f"Error: {e}")
                print(f"\n❌ Error: {e}\n")

        elif choice == "0":

            logger.info("Application terminated.")

            print("\n👋 Thank you for using Weather Analytics Dashboard!\n")

            break

        else:

            logger.warning("Invalid menu choice.")

            print("\n❌ Invalid choice. Please enter a number between 0 and 7.\n")