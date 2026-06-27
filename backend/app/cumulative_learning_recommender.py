from collections import defaultdict
from utils.history.history_logger import load_history

WEIGHT_SCORE = {
    "critical": 3,
    "important": 2,
    "supplementary": 1
}

def generate_cumulative_recommendations(top_k=5):
    history = load_history()

    if not history["attempts"]:
        return "No attempts found yet."

    concept_scores = defaultdict(int)
    concept_context = {}

    for attempt in history["attempts"]:
        disease = attempt["disease"]
        concept = attempt["concept"]

        for level, items in attempt["missing"].items():
            for item in items:
                concept_scores[item] += WEIGHT_SCORE[level]
                concept_context[item] = (disease, concept)

    if not concept_scores:
        return "Great job! No persistent weak areas detected."

    ranked = sorted(concept_scores.items(), key=lambda x: x[1], reverse=True)

    lines = ["📚 CUMULATIVE LEARNING PLAN", "-" * 40]

    for concept_name, score in ranked[:top_k]:
        disease, concept = concept_context[concept_name]
        priority = "High" if score >= 6 else "Medium" if score >= 3 else "Low"

        lines.append(f"• {concept_name.replace('_', ' ')} (Priority: {priority})")
        lines.append(f"  ↳ Review in {disease} → {concept}")

    return "\n".join(lines)
