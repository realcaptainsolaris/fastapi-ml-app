# app/schema.py
from pydantic import BaseModel


class PredictionRequest(BaseModel):
    """Input schema for predictions."""

    data: list[float]


class PredictionResponse(BaseModel):
    """Output schema for predictions."""

    class_id: int
    class_name: str
    probabilities: list[float]
