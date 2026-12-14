"""Prediction helper for trained energy model."""
from src.ml.train import FEATURES

def predict_energy(model, features: dict[str,float]) -> float:
    row={name:[float(features[name])] for name in FEATURES}
    return float(model.predict(row)[0])
