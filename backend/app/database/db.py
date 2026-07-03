import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:password@db:5432/clinic_db",
)

# holds connection to database
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

# like factory for creating sessions(runs once when the app starts)
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


Base= declarative_base()

# Opens a database session
# Gives it to the endpoint
# Closes it when finished
def get_db():
    #  actual session ( runs with every request)
    db= SessionLocal()

    try:
        yield db
    finally:
        db.close()

