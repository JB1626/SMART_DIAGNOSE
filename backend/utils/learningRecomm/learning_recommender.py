# learning_recommender.py

def generate_learning_recommendations(disease: str, concept: str, missing: dict):
    """
    Contextual learning recommender.
    Works for BOTH practice and test.
    """

    if missing["critical"]:
        priority = "High"
        focus = missing["critical"]
    elif missing["important"]:
        priority = "Medium"
        focus = missing["important"]
    elif missing["supplementary"]:
        priority = "Low"
        focus = missing["supplementary"]
    else:
        return None

    lines = []
    lines.append(f"Priority: {priority}")

    for item in focus:
        lines.append(
            f"- Review {item.replace('_', ' ')} in {disease} ({concept})"
        )

    return "\n".join(lines)
