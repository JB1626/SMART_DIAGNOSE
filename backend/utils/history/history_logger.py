# history_logger.py
import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
USER_HISTORY_PATH = os.path.join(DATA_DIR, "user_history.json")

def load_history():
    if not os.path.exists(USER_HISTORY_PATH):
        return {"attempts": []}
    with open(USER_HISTORY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def log_attempt(disease, concept, missing):
    history = load_history()
    history["attempts"].append({
        "disease": disease,
        "concept": concept,
        "missing": missing
    })
    with open(USER_HISTORY_PATH, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)
