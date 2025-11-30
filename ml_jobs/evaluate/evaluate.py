"""Evaluation job.

Loads the model and evaluates it (placeholder logic since we don't have a separate test set in artifact storage yet).
For this demo, we'll just load the model to verify it's readable and log success.
"""

import os
import joblib
import json
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score

ARTIFACT_DIR = "/artifacts"
MODEL_PATH = os.path.join(ARTIFACT_DIR, "models", "model.pkl")
METRICS_PATH = os.path.join(ARTIFACT_DIR, "metrics", "metrics.json")
os.makedirs(os.path.dirname(METRICS_PATH), exist_ok=True)

def evaluate():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Model not found at {MODEL_PATH}")

    print(f"Loading model from {MODEL_PATH}...")
    clf = joblib.load(MODEL_PATH)
    
    print("Loading validation data...")
    # In a real world scenario, we'd load a specific test set saved by the train job.
    # Here we just reload Iris to prove the model works.
    data = load_iris()
    X, y = data.data, data.target
    
    print("Evaluating...")
    y_pred = clf.predict(X)
    acc = accuracy_score(y, y_pred)
    print(f"Overall accuracy: {acc:.4f}")
    
    metrics = {"accuracy": acc}
    with open(METRICS_PATH, "w") as f:
        json.dump(metrics, f)
    print(f"Metrics saved to {METRICS_PATH}")

if __name__ == "__main__":
    evaluate()
