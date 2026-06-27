import os
import json
import random

# --------------------------------------------------
# BASE DIR
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
 )
)
DATA_DIR = os.path.join(BASE_DIR, "data","AssessementDataset")

FEEDBACK_TEMPLATES_PATH = os.path.join(DATA_DIR, "feedback_templates.json")

with open(FEEDBACK_TEMPLATES_PATH, "r", encoding="utf-8") as f:
    TEMPLATES = json.load(f)

# --------------------------------------------------
# UTILS
# --------------------------------------------------

def choose(lst):
    return random.choice(lst)

def prettify(concepts):
    return ", ".join(c.replace("_", " ") for c in concepts)

# --------------------------------------------------
# FEEDBACK RENDERER
# --------------------------------------------------

def render_feedback(evaluation: dict) -> dict:
    score = evaluation["score"]
    covered = evaluation["covered"]
    missing = evaluation["missing"]

    feedback_parts = []

    # -----------------------------
    # Opening
    # -----------------------------
    if score >= 0.75:
        feedback_parts.append(choose(TEMPLATES["openers"]["strong"]))
    elif score >= 0.4:
        feedback_parts.append(choose(TEMPLATES["openers"]["partial"]))
    else:
        feedback_parts.append(choose(TEMPLATES["openers"]["weak"]))

    # -----------------------------
    # Acknowledge positives
    # -----------------------------
    if covered["important"]:
        feedback_parts.append(
            choose(TEMPLATES["acknowledgement"]["important_present"])
            .format(concepts=prettify(covered["important"]))
        )

    if covered["supplementary"]:
        feedback_parts.append(
            choose(TEMPLATES["acknowledgement"]["supplementary_present"])
            .format(concepts=prettify(covered["supplementary"]))
        )

    # -----------------------------
    # Gaps
    # -----------------------------
    if missing["critical"]:
        feedback_parts.append(
            choose(TEMPLATES["core_gap"]["missing_critical"])
        )

    # -----------------------------
    # Improvement guidance
    # -----------------------------
    if missing["critical"]:
        guidance = choose(TEMPLATES["improvement_guidance"]["critical"])
        priority = "High"
    elif missing["important"]:
        guidance = choose(TEMPLATES["improvement_guidance"]["important"])
        priority = "Medium"
    else:
        guidance = choose(TEMPLATES["improvement_guidance"]["supplementary"])
        priority = "Low"

    feedback_parts.append(guidance)

    # -----------------------------
    # Closing
    # -----------------------------
    feedback_parts.append(
        choose(TEMPLATES["closing"]["encouraging"])
        if score < 0.75
        else choose(TEMPLATES["closing"]["neutral"])
    )

    return {
        "verdict": evaluation["verdict"],
        "score": score,
        "priority": priority,
        "feedback_text": " ".join(feedback_parts)
    }


# --------------------------------------------------
# DEBUG TEST
# --------------------------------------------------

if __name__ == "__main__":
    test_eval = {
        "verdict": "Weak understanding of core mechanisms",
        "score": 0.33,
        "covered": {
            "critical": [],
            "important": ["medication_management"],
            "supplementary": []
        },
        "missing": {
            "critical": ["intraocular_pressure_control"],
            "important": [],
            "supplementary": []
        }
    }

    print(json.dumps(render_feedback(test_eval), indent=2))
