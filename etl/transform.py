import pandas as pd
from extract import extract_data


def transform_data(datasets):

    cleaned_data = {}

    print("\nDATA TRANSFORMATION STARTED")
    print("-" * 60)

    for name, df in datasets.items():

        df = df.copy()
        original_rows = len(df)

        # Remove duplicate rows
        df = df.drop_duplicates()

        # Standardize column names
        df.columns = df.columns.str.strip().str.lower()

        # Clean text columns
        for col in df.select_dtypes(include=["object", "string"]).columns:
            df[col] = df[col].str.strip()

        # Standardize ZIP codes
        for col in df.columns:
            if col.endswith("zip_code_prefix"):
                df[col] = df[col].astype("string").str.zfill(5)

        # Convert date columns
        for col in df.columns:
            if any(word in col for word in
                   ["timestamp", "date", "approved_at"]):
                df[col] = pd.to_datetime(
                    df[col], errors="coerce"
                )

        # Handle missing product categories
        if "product_category_name" in df.columns:
            df["product_category_name"] = (
                df["product_category_name"].fillna("unknown")
            )

        # Handle missing review comments
        for col in ["review_comment_title",
                    "review_comment_message"]:
            if col in df.columns:
                df[col] = df[col].fillna("")

        cleaned_data[name] = df

        print(f"Dataset: {name}")
        print(f"Original rows: {original_rows:,}")
        print(f"Cleaned rows: {len(df):,}")
        print(f"Duplicates removed: {original_rows - len(df):,}")
        print(f"Remaining missing values: {df.isna().sum().sum():,}")
        print("-" * 60)

    print("DATA TRANSFORMATION COMPLETED")

    return cleaned_data


if __name__ == "__main__":
    datasets = extract_data()
    transform_data(datasets)
