from tabulate import tabulate
from config.constants import WMO_CODES


def filter_temperature(df):

    try:
        threshold = float(
            input("\nEnter temperature threshold (°C): ")
        )

    except ValueError:
        print("\n❌ Invalid input. Please enter a numeric value.\n")
        return

    result = df[df["temperature"] > threshold].copy()

    if result.empty:
        print(f"\nNo cities found above {threshold}°C.\n")
        return

    result["Condition"] = result["weather_code"].map(
        lambda x: WMO_CODES.get(x, "Unknown")
    )

    result = result.rename(columns={
        "city": "City",
        "country": "Country",
        "temperature": "Temperature (°C)"
    })

    print()

    print(
        tabulate(
            result[
                [
                    "City",
                    "Country",
                    "Temperature (°C)",
                    "Condition"
                ]
            ],
            headers="keys",
            tablefmt="grid",
            showindex=False
        )
    )

    print(f"\n{len(result)} out of {len(df)} cities match the filter.\n")