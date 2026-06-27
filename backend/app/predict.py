# test_disease_model.py
# Sanity testing for sentence-embedding-based disease prediction
# FULLY lazy-loaded (NO internet, NO eager loading)

import joblib
import numpy as np
from sentence_transformers import SentenceTransformer
import os

# --------------------------------------------------
# PATHS
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "disease_embeddings",
    "classifier.joblib"
)

# ✅ LOCAL sentence-transformer path
LOCAL_SENTENCE_MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "sentence_transformer",
    "all-MiniLM-L6-v2"
)

TOP_K = 3

# --------------------------------------------------
# LAZY SINGLETONS
# --------------------------------------------------

_embedder = None
_model = None
_classes = None


def get_embedder():
    global _embedder
    if _embedder is None:
        print("[INFO] Loading local embedding model...")
        _embedder = SentenceTransformer(LOCAL_SENTENCE_MODEL_PATH)
    return _embedder


def get_model():
    global _model, _classes
    if _model is None:
        print("[INFO] Loading disease classifier...")
        _model = joblib.load(MODEL_PATH)
        _classes = _model.classes_
        print("[INFO] Loaded classes:", _classes)
    return _model, _classes


# --------------------------------------------------
# PREDICTION FUNCTION
# --------------------------------------------------

def predict_disease(sentence: str, top_k: int = TOP_K):
    """
    Returns Top-K disease predictions for a symptom sentence
    """

    embedder = get_embedder()
    model, classes = get_model()

    embedding = embedder.encode([sentence])  # (1, 384)
    probs = model.predict_proba(embedding)[0]

    top_indices = np.argsort(probs)[::-1][:top_k]

    return [
        {
            "disease": classes[idx],
            "confidence": round(float(probs[idx]), 4)
        }
        for idx in top_indices
    ]


# --------------------------------------------------
# MANUAL TESTING
# --------------------------------------------------

if __name__ == "__main__":
    print("\n🩺 Disease Prediction Test\n")

    while True:
        text = input("Enter symptom sentence (or 'exit'): ").strip()
        if text.lower() == "exit":
            break

        predictions = predict_disease(text)

        print("\nTop predictions:")
        for i, p in enumerate(predictions, 1):
            print(f"{i}. {p['disease']}  (score={p['confidence']})")

        print("-" * 40)
