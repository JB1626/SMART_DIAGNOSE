import os
import json
import re

# --------------------------------------------------
# BASE DIR
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
 )
)
DATA_DIR = os.path.join(BASE_DIR, "data","AssessementDataset")

CONCEPT_GROUPS_PATH = os.path.join(DATA_DIR, "disease_concept_groups.json")

with open(CONCEPT_GROUPS_PATH, "r", encoding="utf-8") as f:
    DISEASE_CONCEPT_GROUPS = json.load(f)

# --------------------------------------------------
# TEXT NORMALIZATION
# --------------------------------------------------

def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text

# --------------------------------------------------
# GENERIC FALLBACK TERMS
# --------------------------------------------------

GENERIC_TREATMENT_TERMS = {
    "medicine", "medicines", "medication", "treatment", "treat", "drugs"
}

GENERIC_CAUSE_TERMS = {
    "stress", "infection", "genetic", "lifestyle", "obesity", "smoking"
}

# --------------------------------------------------
# SCORING
# --------------------------------------------------

WEIGHT_SCORES = {
    "critical": 3,
    "important": 2,
    "supplementary": 1
}

# --------------------------------------------------
# MATCHING HELPERS
# --------------------------------------------------

def keyword_match(user_text: str, keywords: list) -> bool:
    user_text = normalize(user_text)
    return any(normalize(kw) in user_text for kw in keywords)

def generic_fallback(concept: str, user_text: str) -> bool:
    text = normalize(user_text)

    if concept == "treatment":
        return any(term in text for term in GENERIC_TREATMENT_TERMS)

    if concept == "causes":
        return any(term in text for term in GENERIC_CAUSE_TERMS)

    return False

# --------------------------------------------------
# CORE EVALUATION LOGIC (FIXED)
# --------------------------------------------------

def evaluate_answer(payload: dict) -> dict:
    disease = payload["disease"]
    concept = payload["concept"]
    user_answer = payload["user_answer"]

    rubric = DISEASE_CONCEPT_GROUPS[disease][concept]

    covered = {"critical": [], "important": [], "supplementary": []}
    missing = {"critical": [], "important": [], "supplementary": []}

    earned = 0
    total = 0

    for concept_name, meta in rubric.items():
        weight = meta["weight"]
        keywords = meta["keywords"]

        score_value = WEIGHT_SCORES[weight]
        total += score_value

        matched = keyword_match(user_answer, keywords)

        # ⚠️ GENERIC FALLBACK ONLY FOR SUPPLEMENTARY
        if not matched and weight == "supplementary":
            matched = generic_fallback(concept, user_answer)

        if matched:
            covered[weight].append(concept_name)
            earned += score_value
        else:
            missing[weight].append(concept_name)

    score = earned / total if total > 0 else 0

    # --------------------------------------------------
    # VERDICT LOGIC (UNCHANGED)
    # --------------------------------------------------

    if not missing["critical"] and score >= 0.7:
        verdict = "Strong understanding of core concepts"
    elif not missing["critical"] and score >= 0.4:
        verdict = "Partial but acceptable understanding"
    elif missing["critical"]:
        verdict = "Weak understanding of core mechanisms"
    else:
        verdict = "Needs improvement"

    return {
        "verdict": verdict,
        "score": round(score, 2),
        "covered": covered,
        "missing": missing
    }
