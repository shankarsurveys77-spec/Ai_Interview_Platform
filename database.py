from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.engine import URL

MYSQL_PASSWORD = "0719"

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="0719",
    host="localhost",
    port=3306,
    database="ai_interview_db"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()