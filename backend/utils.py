# backend/utils.py
import numpy as np

RANGES = {
    "N": (0, 500),
    "P": (0, 500),
    "K": (0, 500),
    "temperature": (-10, 60),
    "humidity": (0, 100),
    "ph": (0, 14),
    "rainfall": (0, 10000)
}

def validate_input(payload):
    missing = [k for k in RANGES if k not in payload]
    if missing:
        raise ValueError(f"Missing keys: {missing}")
    for k, (low, high) in RANGES.items():
        v = float(payload[k])
        if not (low <= v <= high):
            raise ValueError(f"{k}={v} out of range [{low},{high}]")
    return True

def top_k_predictions(model, X, k=3):
    probs = model.predict_proba([X])[0]
    idx = np.argsort(probs)[-k:][::-1]
    return [(model.classes_[i], float(probs[i])) for i in idx]
