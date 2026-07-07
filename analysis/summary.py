from tabulate import tabulate
from config.constants import WMO_CODES

def show_summary(df):

    print("show_summary() called")

    table = df.copy()

def show_summary(df):

    table = df.copy()

    table["Condition"] = table["weather_code"].map(
        lambda x: WMO_CODES.get(x, "Unknown")
    )

    table = table.rename(columns={
        "city": "City",
        "country": "Country",
        "temperature": "Temp (°C)",
        "feels_like": "Feels Like",
        "humidity": "Humidity (%)",
        "wind_speed": "Wind (km/h)",
        "pressure": "Pressure (hPa)"
    })

    table = table[
        [
            "City",
            "Country",
            "Temp (°C)",
            "Feels Like",
            "Humidity (%)",
            "Wind (km/h)",
            "Pressure (hPa)",
            "Condition"
        ]
    ]

    print()

    print(
        tabulate(
            table,
            headers="keys",
            tablefmt="grid",
            showindex=False
        )
    )