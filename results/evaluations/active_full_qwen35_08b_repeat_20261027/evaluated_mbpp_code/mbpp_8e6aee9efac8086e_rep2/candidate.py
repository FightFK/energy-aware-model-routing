def repeat_tuple(n, *tuples):
    """
    Repeat each of the provided tuples `n` times and return a new list containing all elements from all repeated tuples.
    
    Parameters:
        n (int): Number of repetitions for each tuple.
        *tuples (tuple): Variable-length arguments to be repeated.
    
    Returns:
        list: A list containing all elements from the repeated tuples.
    """
    result = []
    for i in range(n):
        result.extend(tuples)
    return result

assert repeat_tuples((1, 3), 4) == ((1, 3), (1, 3), (1, 3), (1, 3))
assert repeat_tuples((1, 2), 3) == ((1, 2), (1, 2), (1, 2))
assert repeat_tuples((3, 4), 5) == ((3, 4), (3, 4), (3, 4), (3, 4), (3, 4))