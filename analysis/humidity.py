from tabulate import tabulate


def show_humidity_analysis(df):

    table = df.copy()

    # Severity Label
    def get_severity(humidity):
        if humidity < 40:
            return "DRY"
        elif humidity <= 70:
            return "COMFORTABLE"
        else:
            return "HUMID"

    # Indicator
    def get_indicator(humidity):
        if humidity < 40:
            return "🟢"
        elif humidity <= 70:
            return "🟡"
        else:
            return "🔴"

    table["Severity"] = table["humidity"].apply(get_severity)
    table["Indicator"] = table["humidity"].apply(get_indicator)

    table = table.sort_values(
        by="humidity",
        ascending=False
    )

    table = table.rename(columns={
        "city": "City",
        "humidity": "Humidity (%)"
    })

    print()
    print(
        tabulate(
            table[
                [
                    "City",
                    "Humidity (%)",
                    "Severity",
                    "Indicator"
                ]
            ],
            headers="keys",
            tablefmt="grid",
            showindex=False
        )
    )

    humid = (table["Severity"] == "HUMID").sum()
    comfortable = (table["Severity"] == "COMFORTABLE").sum()
    dry = (table["Severity"] == "DRY").sum()

    avg = table["Humidity (%)"].mean()

    print("\nSummary")
    print(f"🔴 HUMID Cities        : {humid}")
    print(f"🟡 COMFORTABLE Cities : {comfortable}")
    print(f"🟢 DRY Cities         : {dry}")
    print(f"📊 Average Humidity   : {avg:.2f}%")