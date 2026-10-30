def trim_tuples(tuples_list, k):
    """
    Trim each tuple in the given list by removing the first k elements.
    
    Parameters:
    tuples_list (list of tuple): List of tuples to be trimmed
    k (int): Number of elements to remove from the start of each tuple
    
    Returns:
    list of tuple: New list with trimmed tuples
    """
    return [tuple(t[k:]) for t in tuples_list]

assert trim_tuple([(5, 3, 2, 1, 4), (3, 4, 9, 2, 1),(9, 1, 2, 3, 5), (4, 8, 2, 1, 7)], 2) == '[(2,), (9,), (2,), (2,)]'
assert trim_tuple([(5, 3, 2, 1, 4), (3, 4, 9, 2, 1), (9, 1, 2, 3, 5), (4, 8, 2, 1, 7)], 1) == '[(3, 2, 1), (4, 9, 2), (1, 2, 3), (8, 2, 1)]'
assert trim_tuple([(7, 8, 4, 9), (11, 8, 12, 4),(4, 1, 7, 8), (3, 6, 9, 7)], 1) == '[(8, 4), (8, 12), (1, 7), (6, 9)]'