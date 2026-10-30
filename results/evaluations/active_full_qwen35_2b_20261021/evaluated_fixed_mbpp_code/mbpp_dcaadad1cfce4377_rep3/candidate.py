def add_nested_tuples(t1, t2):
    """
    Perform element-wise addition of two nested tuples.
    
    Parameters:
        t1 (tuple): First nested tuple
        t2 (tuple): Second nested tuple
    
    Returns:
        tuple: A new tuple with corresponding elements added together
    
    Raises:
        TypeError: If either input is not a tuple
    """
    if not isinstance(t1, tuple) or not isinstance(t2, tuple):
        raise TypeError("Both inputs must be tuples")
    
    return tuple(a + b for a, b in zip(t1, t2))

assert add_nested_tuples(((1, 3), (4, 5), (2, 9), (1, 10)), ((6, 7), (3, 9), (1, 1), (7, 3))) == ((7, 10), (7, 14), (3, 10), (8, 13))
assert add_nested_tuples(((2, 4), (5, 6), (3, 10), (2, 11)), ((7, 8), (4, 10), (2, 2), (8, 4))) == ((9, 12), (9, 16), (5, 12), (10, 15))
assert add_nested_tuples(((3, 5), (6, 7), (4, 11), (3, 12)), ((8, 9), (5, 11), (3, 3), (9, 5))) == ((11, 14), (11, 18), (7, 14), (12, 17))