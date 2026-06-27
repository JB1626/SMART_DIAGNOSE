# train_disease_embeddings.py
# Sentence Embeddings + Logistic Regression
# Training-only experiment (no inference API yet)

import os
import pandas as pd
import joblib
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

from sentence_transformers import SentenceTransformer


# -------------------------
# 1. Paths & config
# -------------------------

DATA_PATH = "../data/common_medquad_disease_symptom_dataset_expanded.csv"

MODEL_DIR = "../models/disease_embeddings"
os.makedirs(MODEL_DIR, exist_ok=True)

EMBED_MODEL_PATH = os.path.join(MODEL_DIR, "embedding_model_name.txt")
CLF_PATH = os.path.join(MODEL_DIR, "classifier.joblib")


# -------------------------
# 2. Load dataset
# -------------------------

df = pd.read_csv(DATA_PATH)

assert "symptom_text" in df.columns
assert "disease" in df.columns

df = df.dropna()

print("[INFO] Dataset size:", len(df))
print("[INFO] Diseases:", df["disease"].nunique())


# -------------------------
# 3. Train / Test split
# -------------------------

X = df["symptom_text"].tolist()
y = df["disease"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

print("[INFO] Train:", len(X_train), "Test:", len(X_test))


# -------------------------
# 4. Load sentence embedding model
# -------------------------

EMBED_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
embedder = SentenceTransformer(EMBED_MODEL_NAME)

# Save model name for reproducibility
with open(EMBED_MODEL_PATH, "w") as f:
    f.write(EMBED_MODEL_NAME)


# -------------------------
# 5. Encode text → vectors
# -------------------------

X_train_vec = embedder.encode(
    X_train,
    show_progress_bar=True,
    convert_to_numpy=True
)

X_test_vec = embedder.encode(
    X_test,
    show_progress_bar=False,
    convert_to_numpy=True
)

print("[INFO] Embedding shape:", X_train_vec.shape)


# -------------------------
# 6. Train classifier
# -------------------------

clf = LogisticRegression(
    max_iter=2000,
    class_weight="balanced",
    n_jobs=-1
)

clf.fit(X_train_vec, y_train)


# -------------------------
# 7. Evaluation
# -------------------------

y_pred = clf.predict(X_test_vec)

acc = accuracy_score(y_test, y_pred)
print("\n[RESULT] Accuracy:", round(acc, 3))

print("\n[RESULT] Classification report:")
print(classification_report(y_test, y_pred))


# -------------------------
# 8. Save classifier
# -------------------------

joblib.dump(clf, CLF_PATH)

print("\n[INFO] Classifier saved to:", CLF_PATH)
