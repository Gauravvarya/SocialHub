import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(database_url)

class Base(DeclarativeBase):
     pass

def test_fconnection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("Database connected:", result.scalar())
            return True
    except Exception as e:
        print("Connection failed:", e)
        return False


sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
        db = sessionlocal()
        try:
            yield db
        finally:
            db.close()


        class Base(DeclarativeBase):
            pass

