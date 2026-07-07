from tabulate import tabulate


def show_temperature_comparison(df):

    table = df.copy()

    # Difference
    table["Difference"] = (
        table["feels_like"] - table["temperature"]
    ).round(1)

    # Status
    def get_status(diff):
        if diff > 0:
            return "Warmer"
        elif diff < 0:
            return "Cooler"
        else:
            return "Same"

    table["Status"] = table["Difference"].apply(get_status)

    # Sort by temperature (highest first)
    table = table.sort_values(
        by="temperature",
        ascending=False
    )

    # Rename columns
    table = table.rename(columns={
        "city": "City",
        "temperature": "Actual (°C)",
        "feels_like": "Feels Like (°C)"
    })

    # Select columns
    table = table[
        [
            "City",
            "Actual (°C)",
            "Feels Like (°C)",
            "Difference",
            "Status"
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