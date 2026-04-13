# app/main.py

from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.schema import PredictionRequest, PredictionResponse
from app.model import get_model, get_labels
from app.db import get_db, Base, engine
from app import crud

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup + shutdown lifecycle."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def root() -> dict:
    """Health check."""
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
async def predict(
    request: PredictionRequest,
    db: AsyncSession = Depends(get_db),
) -> PredictionResponse:
    """Async prediction endpoint with persistence."""
    logger.info(f"Incoming request: {request.data}")

    model = get_model()
    labels = get_labels()

    # CPU-bound → bleibt sync (wichtig!)
    pred = model.predict([request.data])[0]
    proba = model.predict_proba([request.data])[0]

    await crud.create_prediction(
        db=db,
        input_data=str(request.data),
        predicted_class=int(pred),
        predicted_label=labels[pred],
        probability=float(max(proba)),
    )

    logger.info(f"Stored prediction: {labels[pred]}")

    return PredictionResponse(
        class_id=int(pred),
        class_name=labels[pred],
        probabilities=proba.tolist(),
    )
