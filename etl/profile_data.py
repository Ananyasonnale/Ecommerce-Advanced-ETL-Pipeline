from pathlib import Path
import pandas as pd
from extract import extract_data

BASE_DIR = Path(__file__).resolve().parent.parent


def profile_data(datasets):
    report = []

    print("\nDATA PROFILING STARTED")
    print("-" * 70)

    for name, df in datasets.items():

        missing = int(df.isna().sum().sum())
        duplicates = int(df.duplicated().sum())
        total_cells = df.shape[0] * df.shape[1]

        missing_pct = (
            missing / total_cells * 100
            if total_cells else 0
        )

        report.append({
            "dataset": name,
            "rows": len(df),
            "columns": len(df.columns),
            "missing_values": missing,
            "duplicate_rows": duplicates,
            "missing_percentage": round(missing_pct, 2)
        })

        print(f"\nDataset: {name}")
        print(f"Rows: {len(df):,}")
        print(f"Missing values: {missing:,}")
        print(f"Duplicate rows: {duplicates:,}")
        print(f"Missing percentage: {missing_pct:.2f}%")

        print("\nColumn Data Types:")
        print(df.dtypes)

        print("-" * 70)

    report_df = pd.DataFrame(report)

    output_path = BASE_DIR / "logs" / "data_quality_report.csv"

    report_df.to_csv(output_path, index=False)

    print("\nDATA PROFILING SUMMARY")
    print(report_df.to_string(index=False))

    print("\nData quality report saved successfully.")
    print("DATA PROFILING COMPLETED")

    return report_df


if __name__ == "__main__":
    datasets = extract_data()
    profile_data(datasets)
