def trim_tuples_by_k(tuple_list, k):
    """
    Trims each tuple in the input list by removing the last k elements.
    
    Args:
        tuple_list (list of tuples): List of tuples to process.
        k (int): Number of elements to remove from the end of each tuple.
        
    Returns:
        list of tuples: New list with trimmed tuples.
        
    Raises:
        ValueError: If k is negative or greater than the length of any tuple.
    """
    if k < 0:
        raise ValueError("k must be non-negative.")
    
    result = []
    for t in tuple_list:
        if len(t) <= k:
            raise ValueError(f"k ({k}) is greater than or equal to the length of tuple {t}.")
        result.append(tuple(t[:-k]))
    
    return result

assert trim_tuple([(5, 3, 2, 1, 4), (3, 4, 9, 2, 1),(9, 1, 2, 3, 5), (4, 8, 2, 1, 7)], 2) == '[(2,), (9,), (2,), (2,)]'
assert trim_tuple([(5, 3, 2, 1, 4), (3, 4, 9, 2, 1), (9, 1, 2, 3, 5), (4, 8, 2, 1, 7)], 1) == '[(3, 2, 1), (4, 9, 2), (1, 2, 3), (8, 2, 1)]'
assert trim_tuple([(7, 8, 4, 9), (11, 8, 12, 4),(4, 1, 7, 8), (3, 6, 9, 7)], 1) == '[(8, 4), (8, 12), (1, 7), (6, 9)]'