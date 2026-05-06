import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Database connection URL
# Format: mysql+pymysql://username:password@host/database_name
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:Aa1%40Aa1%40@localhost/adaptive_tutor"
)

# Create SQLAlchemy engine
# pool_pre_ping=True ensures connections are alive before using them
# pool_recycle=3600 recycles connections after 1 hour to prevent stale connections
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
    echo=False  # Set to True for SQL query logging during development
)

# SessionLocal class for creating database sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for SQLAlchemy models
Base = declarative_base()
import models
Base.metadata.create_all(bind=engine)
# Dependency function to get database session
def get_db():
    """
    Generator function that yields a database session.
    Ensures the session is properly closed after use.
    Use as a FastAPI dependency.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
