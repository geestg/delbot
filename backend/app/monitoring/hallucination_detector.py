from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

# =====================================================
# LOAD MODEL
# =====================================================

model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

# =====================================================
# DETECTOR
# =====================================================

def detect_hallucination(
    answer: str,
    retrieval_results: list,
    threshold: float = 0.55
):

    # ================================================
    # EMPTY ANSWER
    # ================================================

    if not answer.strip():

        return True

    # ================================================
    # BUILD CONTEXT
    # ================================================

    context_text = ""

    for r in retrieval_results:

        context_text += r["text"] + "\n"

    # ================================================
    # EMBEDDINGS
    # ================================================

    answer_embedding = model.encode(
        answer,
        convert_to_tensor=True
    )

    context_embedding = model.encode(
        context_text,
        convert_to_tensor=True
    )

    # ================================================
    # SIMILARITY
    # ================================================

    similarity = cos_sim(
        answer_embedding,
        context_embedding
    ).item()

    # ================================================
    # DEBUG
    # ================================================

    print("\n" + "=" * 80)
    print("HALLUCINATION CHECK")
    print("=" * 80)

    print("SIMILARITY:", similarity)

    # ================================================
    # DECISION
    # ================================================

    if similarity < threshold:

        return True

    return False