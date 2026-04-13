from pathlib import Path
import joblib

MODEL_PATH = Path("model/model.joblib")

_model = None
_labels = None


def get_model():
    global _model, _labels

    if _model is None:
        if not MODEL_PATH.exists():
            raise RuntimeError("Model not found. Run training first.")

        data = joblib.load(MODEL_PATH)
        _model = data["model"]
        _labels = data["labels"]

    return _model


def get_labels():
    if _labels is None:
        get_model()
    return _labels
