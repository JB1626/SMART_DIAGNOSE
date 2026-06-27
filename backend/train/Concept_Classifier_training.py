import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

from sentence_transformers import SentenceTransformer

# ----------------------------
# PATHS
# ----------------------------
DATA_PATH = "../data/medquad_augmented.csv"

MODEL_DIR = "../models"
EMBEDDER_PATH = f"{MODEL_DIR}/concept_embedder"
CLASSIFIER_PATH = f"{MODEL_DIR}/concept_classifier.joblib"

# ----------------------------
# LOAD DATA
# ----------------------------
df = pd.read_csv(DATA_PATH)

X = df["question"].astype(str).tolist()
y = df["concept_type"].astype(str).tolist()

# ----------------------------
# TRAIN / TEST SPLIT
# ----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ----------------------------
# SENTENCE EMBEDDINGS
# ----------------------------
embedder = SentenceTransformer("all-MiniLM-L6-v2")

X_train_emb = embedder.encode(
    X_train,
    convert_to_numpy=True,
    show_progress_bar=True
)

X_test_emb = embedder.encode(
    X_test,
    convert_to_numpy=True,
    show_progress_bar=True
)

# ----------------------------
# CLASSIFIER
# ----------------------------
classifier = LogisticRegression(
    max_iter=3000,
    class_weight="balanced"
)

classifier.fit(X_train_emb, y_train)

# ----------------------------
# EVALUATION
# ----------------------------
y_pred = classifier.predict(X_test_emb)

print("Accuracy:", accuracy_score(y_test, y_pred))
print()
print(classification_report(y_test, y_pred))

# ----------------------------
# SAVE MODELS
# ----------------------------
embedder.save(EMBEDDER_PATH)
joblib.dump(classifier, CLASSIFIER_PATH)

print("\nModels saved successfully:")
print("Embedder ->", EMBEDDER_PATH)
print("Classifier ->", CLASSIFIER_PATH)

# ----------------------------
# GENERAL LANGUAGE TEST
# ----------------------------
test_questions = [
    "How do doctors usually find glaucoma?",
    "My eyes hurt and vision is blurry, what could be wrong?",
    "Is there any cure for glaucoma?",
    "Why does pressure build up in the eye?",
    "Explain glaucoma in simple terms",
    "What happens if glaucoma is not treated?",
    "How can someone avoid getting glaucoma?"
]

test_emb = embedder.encode(test_questions, convert_to_numpy=True)
test_preds = classifier.predict(test_emb)

print("\nGeneral language tests (SAVED MODEL):")
for q, p in zip(test_questions, test_preds):
    print(f"{q} -> {p}")
