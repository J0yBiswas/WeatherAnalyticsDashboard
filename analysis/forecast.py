from tabulate import tabulate
from config.constants import WMO_CODES


def show_forecast(df):

    city = input("\nEnter city name: ").strip()

    forecast = df[
        df["city"].str.lower() == city.lower()
    ]

    if forecast.empty:
        print("\n❌ City not found.\n")
        return

    forecast = forecast.copy()

    forecast["Condition"] = forecast["weather_code"].map(
        lambda x: WMO_CODES.get(x, "Unknown")
    )

    forecast["Range"] = (
        forecast["max_temp"] -
        forecast["min_temp"]
    ).round(1)

    forecast = forecast.rename(columns={
        "date": "Date",
        "max_temp": "Max (°C)",
        "min_temp": "Min (°C)",
        "precipitation": "Precip (mm)",
        "wind_speed": "Wind (km/h)"
    })

    print(f"\n7-Day Forecast for {city.title()}\n")

    print(
        tabulate(
            forecast[
                [
                    "Date",
                    "Max (°C)",
                    "Min (°C)",
                    "Range",
                    "Precip (mm)",
                    "Wind (km/h)",
                    "Condition"
                ]
            ],
            headers="keys",
            tablefmt="grid",
            showindex=False
        )
    )

    print("\nSummary")
    print(f"🌡 Highest Temperature : {forecast['Max (°C)'].max()} °C")
    print(f"❄ Lowest Temperature  : {forecast['Min (°C)'].min()} °C")
    print(f"🌧 Total Rainfall      : {forecast['Precip (mm)'].sum():.1f} mm")
    print(f"💨 Max Wind Speed      : {forecast['Wind (km/h)'].max()} km/h")