# respond.py
# FINAL backend response logic
# Concept classification + Disease routing + Knowledge lookup

import os
import joblib
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from pprint import pprint

# ============================================================
# BASE DIR (backend/)
# ============================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ============================================================
# PATHS
# ============================================================

# ---- Concept pipeline ----
CONCEPT_ENCODER_PATH = os.path.join(
    BASE_DIR, "models", "concept_embedder"
)
CONCEPT_CLASSIFIER_PATH = os.path.join(
    BASE_DIR, "models", "concept_classifier.joblib"
)

# ---- Disease pipeline ----
DISEASE_CLASSIFIER_PATH = os.path.join(
    BASE_DIR, "models", "disease_embeddings", "classifier.joblib"
)

# ✅ LOCAL sentence-transformer (NO INTERNET)
LOCAL_SENTENCE_MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "sentence_transformer",
    "all-MiniLM-L6-v2"
)

# ---- Knowledge base ----
KNOWLEDGE_PATH = os.path.join(
    BASE_DIR,
    "data",
    "CoreDatasets",
    "KnowledgeDataset",
    "disease_concept_knowledge_dataset_COMPLETE.csv"
)

TOP_K = 3

# ============================================================
# LAZY-LOADED GLOBALS
# ============================================================

_concept_encoder = None
_concept_classifier = None
_disease_encoder = None
_disease_classifier = None
_knowledge_df = None
_KNOWN_DISEASES = None

# ============================================================
# LOADERS (LAZY, SAFE)
# ============================================================

def get_concept_models():
    global _concept_encoder, _concept_classifier

    if _concept_encoder is None:
        print("[INFO] Loading concept encoder...")
        _concept_encoder = SentenceTransformer(CONCEPT_ENCODER_PATH)

    if _concept_classifier is None:
        print("[INFO] Loading concept classifier...")
        _concept_classifier = joblib.load(CONCEPT_CLASSIFIER_PATH)

    return _concept_encoder, _concept_classifier


def get_disease_models():
    global _disease_encoder, _disease_classifier

    if _disease_encoder is None:
        print("[INFO] Loading local disease embedding model...")
        _disease_encoder = SentenceTransformer(LOCAL_SENTENCE_MODEL_PATH)

    if _disease_classifier is None:
        print("[INFO] Loading disease classifier...")
        _disease_classifier = joblib.load(DISEASE_CLASSIFIER_PATH)

    return _disease_encoder, _disease_classifier


def get_knowledge_base():
    global _knowledge_df, _KNOWN_DISEASES

    if _knowledge_df is None:
        print("[INFO] Loading knowledge base...")
        df = pd.read_csv(KNOWLEDGE_PATH)

        df["disease_key"] = df["disease"].str.lower().str.strip()
        df["concept_key"] = df["concept"].str.lower().str.strip()

        _knowledge_df = df
        _KNOWN_DISEASES = set(df["disease_key"].unique())

    return _knowledge_df, _KNOWN_DISEASES

# ============================================================
# HELPERS
# ============================================================

def predict_concept(text: str) -> str:
    encoder, classifier = get_concept_models()
    embedding = encoder.encode([text])
    pred = classifier.predict(embedding)[0]
    return str(pred).lower().strip()


def detect_explicit_disease(text: str):
    _, known_diseases = get_knowledge_base()
    text_lower = text.lower()

    for disease in known_diseases:
        if disease in text_lower:
            return disease
    return None


def predict_diseases(text: str, top_k: int = TOP_K):
    encoder, classifier = get_disease_models()

    embedding = encoder.encode([text])
    probs = classifier.predict_proba(embedding)[0]
    classes = classifier.classes_

    top_indices = np.argsort(probs)[::-1][:top_k]

    return [
        {
            "disease": classes[idx],
            "confidence": round(float(probs[idx]), 4)
        }
        for idx in top_indices
    ]


def lookup_knowledge(disease: str, concept: str):
    df, _ = get_knowledge_base()

    row = df[
        (df["disease_key"] == disease.lower().strip()) &
        (df["concept_key"] == concept.lower().strip())
    ]

    if row.empty:
        return None

    r = row.iloc[0]
    return {
        "content": r["content"],
        "source_name": r["source_name"],
        "source_url": r["source_url"]
    }

# ============================================================
# MAIN RESPONSE PIPELINE
# ============================================================

def generate_response(user_text: str):
    concept = predict_concept(user_text)
    explicit_disease_key = detect_explicit_disease(user_text)

    if concept == "other":
        concept = "symptoms"

    response = {
        "concept": concept,
        "results": []
    }

    # -------- Focused disease mode --------
    if explicit_disease_key:
        df, _ = get_knowledge_base()
        display_name = df[
            df["disease_key"] == explicit_disease_key
        ]["disease"].iloc[0]

        response["results"].append({
            "disease": display_name,
            "confidence": None,
            "explanation": lookup_knowledge(display_name, concept)
        })

        return response

    # -------- Differential diagnosis mode --------
    for d in predict_diseases(user_text):
        response["results"].append({
            "disease": d["disease"],
            "confidence": d["confidence"],
            "explanation": lookup_knowledge(d["disease"], concept)
        })

    return response

# ============================================================
# LOCAL TEST
# ============================================================

if __name__ == "__main__":
    print("\n🩺 Backend Sanity Tests\n")

    tests = [
        "What causes a heart attack?",
        "What is the treatment for asthma?",
        "Chest pain and shortness of breath",
        "Dry eyes after screen use"
    ]

    for q in tests:
        print("\nQUERY:", q)
        pprint(generate_response(q))
