# main.py
# ============================================================
# ENTRY POINT FOR AI HEALTH SYSTEM
# ============================================================

from app.predict import predict_disease
from app.respond import generate_response
from app.assessement_pipeline import run_assessment
from app.cumulative_learning_recommender import generate_cumulative_recommendations


# ------------------------------------------------------------
# CLI HELPERS
# ------------------------------------------------------------

def divider():
    print("\n" + "=" * 60 + "\n")


# ------------------------------------------------------------
# FEATURE 1 — SYMPTOM CHECKER
# ------------------------------------------------------------

def symptom_checker():
    divider()
    print("🩺 SYMPTOM CHECKER")
    print("Describe your symptoms (natural language):\n")

    text = input("> ").strip()
    results = predict_disease(text)

    print("\n🔍 Possible conditions:\n")
    for i, r in enumerate(results, 1):
        print(f"{i}. {r['disease']} (confidence = {r['confidence']})")


# ------------------------------------------------------------
# FEATURE 2 — MEDICAL QUESTION ANSWERING
# ------------------------------------------------------------

def medical_qa():
    divider()
    print("📖 MEDICAL QUESTION ANSWERING")
    print("Ask a medical question:\n")

    text = input("> ").strip()
    response = generate_response(text)

    print(f"\nDetected concept: {response['concept']}\n")

    for r in response["results"]:
        print(f"🦠 Disease: {r['disease']}")
        if r["confidence"] is not None:
            print(f"   Confidence: {r['confidence']}")

        if r["explanation"]:
            print("\n📚 Explanation:")
            print(r["explanation"]["content"])
            print(f"\nSource: {r['explanation']['source_name']}")
            print(f"URL: {r['explanation']['source_url']}")
        else:
            print("No explanation found.")

        print("-" * 40)


# ------------------------------------------------------------
# FEATURE 3 — ASSESSMENT (PRACTICE / TEST)
# ------------------------------------------------------------

def assessment_mode():
    divider()
    run_assessment()


# ------------------------------------------------------------
# FEATURE 4 — CUMULATIVE LEARNING RECOMMENDATION
# ------------------------------------------------------------

def cumulative_learning():
    divider()
    print("📊 CUMULATIVE LEARNING ANALYSIS\n")
    plan = generate_cumulative_recommendations()
    print(plan)


# ------------------------------------------------------------
# MAIN MENU
# ------------------------------------------------------------

def main():
    while True:
        divider()
        print("🧠 AI HEALTH SYSTEM\n")
        print("Choose an option:\n")
        print("1. Symptom Checker (predict possible diseases)")
        print("2. Ask a Medical Question")
        print("3. Practice / Test Medical Knowledge")
        print("4. View My Learning Progress")
        print("5. Exit\n")

        choice = input("Enter choice (1–5): ").strip()

        if choice == "1":
            symptom_checker()
        elif choice == "2":
            medical_qa()
        elif choice == "3":
            assessment_mode()
        elif choice == "4":
            cumulative_learning()
        elif choice == "5":
            print("\n👋 Exiting. Take care!")
            break
        else:
            print("❌ Invalid choice. Please try again.")


# ------------------------------------------------------------
# ENTRY POINT
# ------------------------------------------------------------

if __name__ == "__main__":
    main()
