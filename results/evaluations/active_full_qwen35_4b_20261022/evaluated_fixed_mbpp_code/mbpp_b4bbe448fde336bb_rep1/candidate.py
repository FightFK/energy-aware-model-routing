def remove_tuples_with_length_k(data, k):
    """
    Removes all tuples from the input list that have length k.
    
    Args:
        data (list): A list containing elements, some of which may be tuples.
        k (int): The length of tuples to remove.
        
    Returns:
        list: A new list with tuples of length k removed.
    """
    return [item for item in data if not isinstance(item, tuple) or len(item) != k]

assert remove_tuples([(4, 5), (4, ), (8, 6, 7), (1, ), (3, 4, 6, 7)] , 1) == [(4, 5), (8, 6, 7), (3, 4, 6, 7)]
assert remove_tuples([(4, 5), (4,5), (6, 7), (1, 2, 3), (3, 4, 6, 7)] ,2) == [(1, 2, 3), (3, 4, 6, 7)]
assert remove_tuples([(1, 4, 4), (4, 3), (8, 6, 7), (1, ), (3, 6, 7)] , 3) == [(4, 3), (1,)]