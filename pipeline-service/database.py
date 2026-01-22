import os
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import OperationalError

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:password@postgres:5432/customer_db"
)

Base = declarative_base()

def get_engine():
    retries = 10
    while retries:
        try:
            engine = create_engine(DATABASE_URL)
            engine.connect()
            print("✅ Database connection successful")
            return engine
        except OperationalError:
            retries -= 1
            print("⏳ Database not ready, retrying in 3 seconds...")
            time.sleep(3)
    raise Exception("❌ Database connection failed after retries")

engine = get_engine()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
