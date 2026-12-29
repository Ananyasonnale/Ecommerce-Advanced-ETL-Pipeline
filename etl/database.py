import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


def get_engine():

    connection_url = URL.create(
        drivername="mysql+pymysql",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME")
    )

    engine = create_engine(
        connection_url,
        pool_pre_ping=True
    )

    return engine


def test_connection():

    engine = get_engine()

    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT DATABASE()")
            )

            print("MYSQL CONNECTION SUCCESSFUL")
            print("Connected database:", result.scalar())

    finally:
        engine.dispose()


if __name__ == "__main__":
    test_connection()
