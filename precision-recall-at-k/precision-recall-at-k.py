def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    top_k = recommended[:k]
    rel = set(relevant)
    hits = sum(item in rel for item in top_k)
    precision = hits/k
    recall = hits/len(relevant)
    return [precision, recall]