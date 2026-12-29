from extract import extract_data
from transform import transform_data
from database import get_engine
from sqlalchemy import text


def load_data(cleaned_data):

    engine = get_engine()

    print("\nDATA LOADING STARTED")
    print("-" * 60)

    try:
        for name, df in cleaned_data.items():

            table_name = name.replace("olist_", "")
            table_name = table_name.replace("_dataset", "")

            df.to_sql(
                name=table_name,
                con=engine,
                if_exists="fail",
                index=False,
                chunksize=2000
            )

            with engine.connect() as connection:
                result = connection.execute(
                    text(f"SELECT COUNT(*) FROM `{table_name}`")
                )
                loaded_rows = result.scalar()

            print(f"Table: {table_name}")
            print(f"Expected rows: {len(df):,}")
            print(f"Loaded rows: {loaded_rows:,}")

            if loaded_rows != len(df):
                raise ValueError("Row count mismatch")

            print("Validation: PASSED")
            print("-" * 60)

        print("DATA LOADING COMPLETED SUCCESSFULLY")

    finally:
        engine.dispose()


if __name__ == "__main__":
    datasets = extract_data()
    cleaned_data = transform_data(datasets)
    load_data(cleaned_data)
