# app/main.py
import logging

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.schema import PredictionRequest, PredictionResponse
from app.model import get_model, get_labels
from app.db import get_db, Base, engine
from app import crud


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)
app = FastAPI()


@app.get("/")
def root() -> dict:
    """Health check endpoint."""
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(
    request: PredictionRequest,
    db: Session = Depends(get_db),
) -> PredictionResponse:
    """Perform prediction and store result in database."""
    logger.info(f"Incoming request: {request.data}")
    model = get_model()
    labels = get_labels()

    pred = model.predict([request.data])[0]
    proba = model.predict_proba([request.data])[0]

    crud.create_prediction(
        db=db,
        input_data=str(request.data),
        predicted_class=int(pred),
        predicted_label=labels[pred],
        probability=float(max(proba)),
    )
    logger.info(
        f"Prediction: class={pred}, label={labels[pred]}, prob={max(proba):.4f}"
    )

    return PredictionResponse(
        class_id=int(pred),
        class_name=labels[pred],
        probabilities=proba.tolist(),
    )
