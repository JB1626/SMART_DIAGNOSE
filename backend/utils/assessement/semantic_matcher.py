from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load once (global)
MODEL = SentenceTransformer("all-MiniLM-L6-v2")


def embed(text: str) -> np.ndarray:
    return MODEL.encode([text])


def semantic_match(user_text: str, keyword_phrases: list, threshold=0.6) -> bool:
    """
    Returns True if user_text semantically matches ANY keyword phrase
    """

    user_vec = embed(user_text)

    for phrase in keyword_phrases:
        phrase_vec = embed(phrase)
        sim = cosine_similarity(user_vec, phrase_vec)[0][0]

        if sim >= threshold:
            return True

    return False
