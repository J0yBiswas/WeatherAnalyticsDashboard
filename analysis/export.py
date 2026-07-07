import pandas as pd


def export_analysis(df):

    output_file = "data/export_analysis.csv"

    df.to_csv(output_file, index=False)

    print(f"\n✅ Analysis exported successfully!")

    print(f"📄 Saved to: {output_file}\n")