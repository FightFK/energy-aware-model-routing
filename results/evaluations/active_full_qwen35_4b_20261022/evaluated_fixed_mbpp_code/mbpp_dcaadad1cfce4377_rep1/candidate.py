def add_nested_tuples(tuple1, tuple2):
    """
    Performs index-wise addition of elements in two nested tuples.
    
    Args:
        tuple1 (tuple): First nested tuple.
        tuple2 (tuple): Second nested tuple.
        
    Returns:
        tuple: A new nested tuple with the sum of corresponding elements.
        
    Raises:
        ValueError: If the input tuples are not of equal length or contain non-numeric types.
    """
    if len(tuple1) != len(tuple2):
        raise ValueError("Input tuples must have the same length.")
    
    result = []
    for t1, t2 in zip(tuple1, tuple2):
        if not isinstance(t1, (int, float)) or not isinstance(t2, (int, float)):
            raise TypeError("Elements must be numeric types.")
        result.append(t1 + t2)
    
    return tuple(result)

# Example usage:
# tuple_a = ((1, 2), (3, 4))
# tuple_b = ((5, 6), (7, 8))
# print(add_nested_tuples(tuple_a, tuple_b))  # Output: ((6, 8), (10, 12))

assert add_nested_tuples(((1, 3), (4, 5), (2, 9), (1, 10)), ((6, 7), (3, 9), (1, 1), (7, 3))) == ((7, 10), (7, 14), (3, 10), (8, 13))
assert add_nested_tuples(((2, 4), (5, 6), (3, 10), (2, 11)), ((7, 8), (4, 10), (2, 2), (8, 4))) == ((9, 12), (9, 16), (5, 12), (10, 15))
assert add_nested_tuples(((3, 5), (6, 7), (4, 11), (3, 12)), ((8, 9), (5, 11), (3, 3), (9, 5))) == ((11, 14), (11, 18), (7, 14), (12, 17))