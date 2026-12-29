import subprocess
import sys
import logging
import time
from pathlib import Path
from sqlalchemy import inspect
from database import get_engine

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_stage(script):
    print(f"\nRunning: {script}")
    logging.info(f"Started: {script}")

    subprocess.run(
        [sys.executable, str(BASE_DIR / "etl" / script)],
        cwd=BASE_DIR,
        check=True
    )

    logging.info(f"Completed: {script}")


def run_pipeline():
    start_time = time.time()

    print("ETL PIPELINE STARTED")
    logging.info("ETL pipeline started")

    try:
        run_stage("extract.py")
        run_stage("profile_data.py")
        run_stage("transform.py")
        run_stage("database.py")

        engine = get_engine()

        try:
            existing_tables = inspect(engine).get_table_names()
        finally:
            engine.dispose()

        if existing_tables:
            print("\nExisting tables detected.")
            print("Loading skipped to protect existing data.")
            logging.info("Loading skipped: existing tables")
        else:
            run_stage("load.py")
        run_stage("validate.py")

        duration = time.time() - start_time

        print("\nPIPELINE RUN COMPLETED SUCCESSFULLY")
        print(f"Execution time: {duration:.2f} seconds")

        logging.info(
            f"Pipeline completed in {duration:.2f} seconds"
        )

    except Exception:
        logging.exception("Pipeline failed")
        print("\nPIPELINE FAILED")
        print("Check logs/pipeline.log")
        sys.exit(1)


if __name__ == "__main__":
    run_pipeline()
