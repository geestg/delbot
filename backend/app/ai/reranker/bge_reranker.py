from FlagEmbedding import FlagReranker

from app.core.debug import (
    debug_log
)


reranker = FlagReranker(
    "BAAI/bge-reranker-base",
    use_fp16=False
)


def rerank_results(query, results):

    if not results:
        return []

    pairs = []

    valid_results = []

    for result in results:

        text = result.get("text", "")

        if text.strip():

            pairs.append(
                [query, text]
            )

            valid_results.append(
                result
            )

    if not pairs:
        return results

    scores = reranker.compute_score(
        pairs
    )

    if isinstance(scores, float):
        scores = [scores]

    reranked = []

    for idx, result in enumerate(valid_results):

        result["rerank_score"] = float(
            scores[idx]
        )

        reranked.append(result)

    reranked = sorted(
        reranked,
        key=lambda x: x["rerank_score"],
        reverse=True
    )

    debug_log(
        f"\nRERANKED RESULTS: {len(reranked)}"
    )

    return reranked