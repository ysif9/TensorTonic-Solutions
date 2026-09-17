import math

def ndcg(relevance_scores: list, k: int) -> float:
    """
    Returns NDCG as a float.
    """
    s = sorted(relevance_scores, reverse=True)
    dcg = sum((2**r - 1)/math.log2(i + 2) for i,r in enumerate(relevance_scores[:k]))
    idcg = sum((2**r - 1)/math.log2(i + 2) for i,r in enumerate(s[:k]))

    return dcg/idcg if idcg else 0.0