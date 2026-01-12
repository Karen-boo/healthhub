from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
import time

# Get connection details from environment variables
DB_USER = os.getenv("DB_USER", "admin")
DB_PASS = os.getenv("DB_PASSWORD", "healthhub_secure_2026")
DB_HOST = os.getenv("DB_HOST", "database")
DB_NAME = os.getenv("DB_NAME", "patient_db")

# Construct the SQLAlchemy URL
DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:3306/{DB_NAME}"

# The engine is the starting point for SQLAlchemy
# 'pool_pre_ping' checks the connection before using it to prevent 'server gone away' errors
engine = create_engine(
    DATABASE_URL, 
    pool_pre_ping=True,
    pool_recycle=3600
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    """
    Dependency function to get a database session.
    Ensures the connection is closed after the request is finished.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def wait_for_db():
    """
    Helper function to wait for the database to become available 
    before starting the FastAPI application.
    """
    retries = 10
    while retries > 0:
        try:
            conn = engine.connect()
            conn.close()
            print("Database connection successful!")
            return
        except Exception as e:
            print(f"Database not ready yet... {e}")
            retries -= 1
            time.sleep(3)
    raise Exception("Could not connect to the database.")