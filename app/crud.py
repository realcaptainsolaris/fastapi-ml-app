# app/crud.py
from sqlalchemy.orm import Session
from app.models import Prediction


def create_prediction(
    db: Session,
    input_data: str,
    predicted_class: int,
    predicted_label: str,
    probability: float,
) -> Prediction:
    """Persist a prediction in the database."""
    obj = Prediction(
        input_data=input_data,
        predicted_class=predicted_class,
        predicted_label=predicted_label,
        probability=probability,
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj
