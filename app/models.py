# app/models
from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime
from app.db import Base


class Prediction(Base):
    """Stores prediction requests and results."""

    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    input_data = Column(String)
    predicted_class = Column(Integer)
    predicted_label = Column(String)
    probability = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
