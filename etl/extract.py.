from pathlib import Path
import pandas as pd

# Locate the data folder
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def extract_data():
    datasets = {}

    # Find all CSV files
    csv_files = sorted(DATA_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError("No CSV files found.")

    print("\nETL DATA EXTRACTION STARTED")
    print("-" * 60)

    # Extract each dataset
    for file in csv_files:
        try:
            df = pd.read_csv(file)
            datasets[file.stem] = df

            print(f"Extracted: {file.name}")
            print(f"Rows: {len(df):,}")
            print(f"Columns: {len(df.columns)}")
            print("-" * 60)

        except Exception as error:
            print(f"Extraction failed: {file.name}")
            raise error

    print(f"\nTotal datasets extracted: {len(datasets)}")
    print("DATA EXTRACTION COMPLETED SUCCESSFULLY")

    return datasets


if __name__ == "__main__":
    extract_data()
