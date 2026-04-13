# app/crud.py
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Prediction


async def create_prediction(
    db: AsyncSession,
    input_data: str,
    predicted_class: int,
    predicted_label: str,
    probability: float,
) -> Prediction:
    """Persist prediction asynchronously."""
    obj = Prediction(
        input_data=input_data,
        predicted_class=predicted_class,
        predicted_label=predicted_label,
        probability=probability,
    )
    db.add(obj)
    await db.commit()
    await db.refresh(obj)
    return obj
