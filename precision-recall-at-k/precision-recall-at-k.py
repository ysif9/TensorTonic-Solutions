def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    rel = set(relevant)
    numerator = 0
    for num in recommended[:k]:
        if num in rel:
            numerator += 1
    return [numerator/k, numerator/len(relevant)]