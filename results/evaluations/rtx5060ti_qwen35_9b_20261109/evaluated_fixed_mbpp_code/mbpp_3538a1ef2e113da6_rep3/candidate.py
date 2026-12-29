def trim_tuples(tuple_list, k):
    """
    Trims each tuple in the list by removing the last k elements.
    
    Args:
        tuple_list (list of tuples): The input list of tuples.
        k (int): Number of elements to remove from the end of each tuple.
        
    Returns:
        list of tuples: New list with trimmed tuples.
    """
    return [t[:-k] if len(t) > k else t[:0] for t in tuple_list]

assert trim_tuple([(5, 3, 2, 1, 4), (3, 4, 9, 2, 1),(9, 1, 2, 3, 5), (4, 8, 2, 1, 7)], 2) == '[(2,), (9,), (2,), (2,)]'
assert trim_tuple([(5, 3, 2, 1, 4), (3, 4, 9, 2, 1), (9, 1, 2, 3, 5), (4, 8, 2, 1, 7)], 1) == '[(3, 2, 1), (4, 9, 2), (1, 2, 3), (8, 2, 1)]'
assert trim_tuple([(7, 8, 4, 9), (11, 8, 12, 4),(4, 1, 7, 8), (3, 6, 9, 7)], 1) == '[(8, 4), (8, 12), (1, 7), (6, 9)]'