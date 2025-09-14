from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
from utils import validate_input, top_k_predictions
import os

# --- Load model with absolute path ---
BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "models", "crop_recommendation_model.pkl")
MODEL = joblib.load(MODEL_PATH)

# --- Init app ---
app = Flask(__name__)
CORS(app)

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/predict", methods=["POST"])
def predict():
    payload = request.json or {}
    try:
        validate_input(payload)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

    X = [float(payload[k]) for k in ["N","P","K","temperature","humidity","ph","rainfall"]]
    top3 = top_k_predictions(MODEL, X, k=3)
    return jsonify({"recommendations": [{"crop": c, "score": s} for c, s in top3]})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
