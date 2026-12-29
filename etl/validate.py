import pandas as pd
from pathlib import Path
from sqlalchemy import text
from database import get_engine

BASE_DIR = Path(__file__).resolve().parent.parent

def validate_data():

    engine = get_engine()
    results = []

    expected_rows = {
        "customers": 99441,
        "geolocation": 738332,
        "order_items": 112650,
        "order_payments": 103886,
        "order_reviews": 99224,
        "orders": 99441,
        "products": 32951,
        "sellers": 3095,
        "product_category_name_translation": 71
    }

    print("AUTOMATED DATA VALIDATION STARTED")
    print("-" * 60)

    try:
        with engine.connect() as conn:

            for table, expected in expected_rows.items():

                actual = conn.execute(
                    text(f"SELECT COUNT(*) FROM `{table}`")
                ).scalar()

                status = "PASSED" if actual == expected else "FAILED"

                results.append({
                    "check": f"{table} row count",
                    "expected": expected,
                    "actual": actual,
                    "status": status
                })

            unique_keys = {
                "customers": "customer_id",
                "orders": "order_id",
                "products": "product_id",
                "sellers": "seller_id"
            }

            for table, column in unique_keys.items():

                query = f"""
                SELECT COUNT(*) - COUNT(DISTINCT {column})
                FROM {table}
                """

                actual = conn.execute(text(query)).scalar()

                results.append({
                    "check": f"{table} key validation",
                    "expected": 0,
                    "actual": actual,
                    "status": "PASSED" if actual == 0 else "FAILED"
                })

            relationships = [
                ("orders", "customers", "customer_id"),
                ("order_items", "orders", "order_id"),
                ("order_items", "products", "product_id"),
                ("order_items", "sellers", "seller_id")
            ]

            for child, parent, key in relationships:

                query = f"""
                SELECT COUNT(*)
                FROM {child} c
                LEFT JOIN {parent} p
                ON c.{key} = p.{key}
                WHERE p.{key} IS NULL
                """

                actual = conn.execute(text(query)).scalar()

                results.append({
                    "check": f"{child} to {parent}",
                    "expected": 0,
                    "actual": actual,
                    "status": "PASSED" if actual == 0 else "FAILED"
                })

    finally:
        engine.dispose()

    report = pd.DataFrame(results)

    log_dir = BASE_DIR / "logs"
    log_dir.mkdir(exist_ok=True)

    report.to_csv(
        log_dir / "validation_report.csv",
        index=False
    )

    print(report.to_string(index=False))

    passed = (report["status"] == "PASSED").sum()
    failed = (report["status"] == "FAILED").sum()

    print("-" * 60)
    print(f"Total checks: {len(report)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print("Validation report saved successfully.")

    if failed > 0:
        raise SystemExit("DATA VALIDATION FAILED")

    print("ALL DATA VALIDATION CHECKS PASSED")


if __name__ == "__main__":
    validate_data()
