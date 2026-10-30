def remove_tuples_by_length(tuples, k):
    """
    Remove all tuples from the list that have exactly k elements.

    Parameters:
        tuples (list of tuple or list): List containing tuples to filter.
        k (int): The length of tuples to remove.

    Returns:
        list: A new list with all tuples of length k removed.
    """
    return [t for t in tuples if len(t) != k]

assert remove_tuples([(4, 5), (4, ), (8, 6, 7), (1, ), (3, 4, 6, 7)] , 1) == [(4, 5), (8, 6, 7), (3, 4, 6, 7)]
assert remove_tuples([(4, 5), (4,5), (6, 7), (1, 2, 3), (3, 4, 6, 7)] ,2) == [(1, 2, 3), (3, 4, 6, 7)]
assert remove_tuples([(1, 4, 4), (4, 3), (8, 6, 7), (1, ), (3, 6, 7)] , 3) == [(4, 3), (1,)]