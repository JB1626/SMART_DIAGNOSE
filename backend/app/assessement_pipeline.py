# backend/features/assessment/assessment_pipeline.py

from utils.assessement.question_generator import generate_question_payload
from utils.assessement.answer_evaluator import evaluate_answer
from utils.assessement.feedback_renderer import render_feedback
from utils.learningRecomm.learning_recommender import generate_learning_recommendations
from utils.history.history_logger import log_attempt, load_history

def run_assessment():
    print("\n🧠 Medical Knowledge Assessment\n")

    print("Choose mode:")
    print("1. Test mode (exam-like)")
    print("2. Practice mode (learning)")

    choice = input("\nEnter choice (1 or 2): ").strip()

    if choice == "1":
        mode = "test"
        print("\n=== TEST MODE ===")
    elif choice == "2":
        mode = "practice"
        print("\n=== PRACTICE MODE ===")
    else:
        print("❌ Invalid choice")
        return

    # --------------------------------------------------
    # QUESTION SELECTION
    # --------------------------------------------------

    if mode == "practice":
        from utils.assessement.question_generator import DISEASE_KB

        print("\nAvailable diseases:")
        for d in DISEASE_KB:
            print("-", d)

        disease = input("\nEnter disease exactly: ").strip()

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
        payload = generate_question_payload(mode="random")

    print(f"\n📌 Topic: {payload['disease']}")
    print(f"❓ Question: {payload['question']}")

    user_answer = input("\n✍️ Your answer: ").strip()

    # --------------------------------------------------
    # EVALUATION
    # --------------------------------------------------

    evaluation = evaluate_answer({
        "disease": payload["disease"],
        "concept": payload["concept"],
        "user_answer": user_answer
    })

    feedback = render_feedback(evaluation)

    # --------------------------------------------------
    # DISPLAY FEEDBACK
    # --------------------------------------------------

    print("\n📝 Feedback")
    print("-" * 50)
    print(f"Verdict: {feedback['verdict']}")
    print(f"Score: {feedback['score']}\n")
    print(feedback["feedback_text"])

    # --------------------------------------------------
    # PRACTICE MODE → IMMEDIATE LEARNING RECOMMENDER
    # --------------------------------------------------

    if mode == "test":
        recommendation = generate_learning_recommendations(
            disease=payload["disease"],
            concept=payload["concept"],
            missing=evaluation["missing"]
        )

        if recommendation:
            print("\n📚 What to study next")
            print("-" * 50)
            print(recommendation)

    # --------------------------------------------------
    # TEST MODE → SAVE ATTEMPT ONLY
    # --------------------------------------------------

    if mode == "test":
        log_attempt(
            disease=payload["disease"],
            concept=payload["concept"],
            missing=evaluation["missing"]
        )
        print("\n✅ Answer saved for cumulative analysis")

    print("\n----------------------------------------------\n")


if __name__ == "__main__":
    run_assessment()
