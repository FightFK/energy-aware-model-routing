def trim_tuple_by_k(tuples, k):
    """
    Trim each tuple from the input list by removing exactly k elements.
    
    Parameters:
        tuples (list of tuples): List of tuples to process.
        k (int): Number of elements to remove from each tuple.
    
    Returns:
        list of lists: Each original tuple with k elements removed, or empty list if k > len(tuple).
    """
    result = []
    for i, (t, length) in enumerate(tuples):
        if length <= k:
            continue  # Skip tuples that don't have enough elements
        remaining = length - k
        trimmed = t[:remaining] + t[remaining:]
        result.append(trimmed)
    return result

assert trim_tuple([(5, 3, 2, 1, 4), (3, 4, 9, 2, 1),(9, 1, 2, 3, 5), (4, 8, 2, 1, 7)], 2) == '[(2,), (9,), (2,), (2,)]'
assert trim_tuple([(5, 3, 2, 1, 4), (3, 4, 9, 2, 1), (9, 1, 2, 3, 5), (4, 8, 2, 1, 7)], 1) == '[(3, 2, 1), (4, 9, 2), (1, 2, 3), (8, 2, 1)]'
assert trim_tuple([(7, 8, 4, 9), (11, 8, 12, 4),(4, 1, 7, 8), (3, 6, 9, 7)], 1) == '[(8, 4), (8, 12), (1, 7), (6, 9)]'