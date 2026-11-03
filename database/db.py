from sqlalchemy import create_engine, Column, Integer, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
from pathlib import Path


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[1]

# SQLite database path
DATABASE_URL = f"sqlite:///{(BASE_DIR / 'database' / 'heart_disease.db').as_posix()}"

# Database connection
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# Prediction history table
class PredictionHistory(Base):

    __tablename__ = "prediction_history"

    id = Column(Integer, primary_key=True, index=True)

    age = Column(Integer)
    sex = Column(Integer)
    cp = Column(Integer)
    trestbps = Column(Float)
    chol = Column(Float)
    fbs = Column(Integer)
    restecg = Column(Integer)
    thalach = Column(Float)
    exang = Column(Integer)
    oldpeak = Column(Float)
    slope = Column(Integer)
    ca = Column(Float)
    thal = Column(Float)

    prediction = Column(Integer)
    disease_probability = Column(Float)

    created_at = Column(DateTime, default=datetime.utcnow)


# Create database tables
Base.metadata.create_all(bind=engine)