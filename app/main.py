from fastapi import FastAPI
from app.schema import PredictionRequest
from app.model import get_model, get_labels

app = FastAPI()


@app.get("/")
def root():
    return {"status": "ok"}


@app.post("/predict")
def predict(request: PredictionRequest):
    model = get_model()
    labels = get_labels()

    pred = model.predict([request.data])[0]
    proba = model.predict_proba([request.data])[0]

    return {
        "class_id": int(pred),
        "class_name": labels[pred],
        "probabilities": proba.tolist(),
    }
