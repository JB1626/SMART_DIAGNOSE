import json
import random
import os

# --------------------------------------------------
# BASE DIR
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

DATA_DIR = os.path.join(BASE_DIR, "data", "AssessementDataset")

DISEASE_KB_PATH = os.path.join(DATA_DIR, "disease_knowledge.json")
TEMPLATE_PATH = os.path.join(DATA_DIR, "question_templates.json")

# --------------------------------------------------
# SAFETY CHECKS (VERY IMPORTANT)
# --------------------------------------------------

if not os.path.exists(DISEASE_KB_PATH):
    raise FileNotFoundError(f"Missing file: {DISEASE_KB_PATH}")

if not os.path.exists(TEMPLATE_PATH):
    raise FileNotFoundError(f"Missing file: {TEMPLATE_PATH}")

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

with open(DISEASE_KB_PATH, "r", encoding="utf-8") as f:
    DISEASE_KB = json.load(f)

with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
    QUESTION_TEMPLATES = json.load(f)

# --------------------------------------------------
# CORE LOGIC
# --------------------------------------------------

def generate_question(disease, concept):
    templates = QUESTION_TEMPLATES[concept]["templates"]
    template = random.choice(templates)
    return template.format(disease=disease)

def generate_question_payload(mode="random", disease=None, concept=None):
    if mode == "random":
        disease = random.choice(list(DISEASE_KB.keys()))
        concept = random.choice(list(DISEASE_KB[disease].keys()))

    elif mode == "manual":
        if disease not in DISEASE_KB:
            raise ValueError(f"Invalid disease: {disease}")
        if concept not in DISEASE_KB[disease]:
            raise ValueError(f"Invalid concept: {concept}")

    else:
        raise ValueError("Mode must be 'random' or 'manual'")

    return {
        "disease": disease,
        "concept": concept,
        "question": generate_question(disease, concept)
    }
#--------------------------------------------------
# CLI
# --------------------------------------------------

def main():
    print("\n🧠 Medical Knowledge Test\n")
    print("1. Select topic yourself")
    print("2. Random test")

    choice = input("\nEnter choice: ").strip()

    if choice == "1":
        print("\nAvailable diseases:")
        for d in DISEASE_KB:
            print("-", d)

        disease = input("\nEnter disease: ").strip()

        print("\nAvailable concepts:")
        for c in DISEASE_KB[disease]:
            print("-", c)

        concept = input("\nEnter concept: ").strip()

        payload = generate_question_payload(
            mode="manual",
            disease=disease,
            concept=concept
        )
    else:
        payload = generate_question_payload()

    print("\n❓ Question:")
    print(payload["question"])

    payload["user_answer"] = input("\n✍️ Your answer: ").strip()
    return payload

if __name__ == "__main__":
    main()
