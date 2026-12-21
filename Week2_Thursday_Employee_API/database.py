import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("Database URL is missing")

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)
class Base(DeclarativeBase):
    pass
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
