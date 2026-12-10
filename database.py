
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from .config import (
    DB_HOST,
    DB_PORT,
    DB_USER,
    DB_PASSWORD,
    DB_NAME
)

# MySQL database connection
database_url = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(
    database_url,
    pool_pre_ping=True,
    pool_recycle=3600
)


# Test database connection
def test_connection():
    try:
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT DATABASE(), VERSION()")
            )

            database, version = result.fetchone()

            print("Database connected successfully!")
            print("Database:", database)
            print("MySQL Version:", version)

    except Exception as error:
        print("Database connection failed!")
        print(error)


if __name__ == "__main__":
    test_connection()
