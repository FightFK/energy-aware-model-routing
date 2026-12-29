def add_nested_tuples(t1, t2):
    """
    Performs element-wise addition of two nested tuples.
    
    Args:
        t1 (tuple): First nested tuple.
        t2 (tuple): Second nested tuple.
        
    Returns:
        tuple: A new tuple with elements added index-wise.
    """
    if len(t1) != len(t2):
        raise ValueError("Tuples must have the same length for element-wise addition.")
    
    result = []
    for i in range(len(t1)):
        elem1 = t1[i]
        elem2 = t2[i]
        
        # Check if elements are tuples (nested) or numbers
        if isinstance(elem1, tuple) and isinstance(elem2, tuple):
            # Recursively add nested tuples
            result.append(add_nested_tuples(elem1, elem2))
        elif isinstance(elem1, (int, float)) and isinstance(elem2, (int, float)):
            # Add numbers
            result.append(elem1 + elem2)
        else:
            raise TypeError(f"Unsupported types at index {i}: {type(elem1)} and {type(elem2)}")
    
    return tuple(result)

assert add_nested_tuples(((1, 3), (4, 5), (2, 9), (1, 10)), ((6, 7), (3, 9), (1, 1), (7, 3))) == ((7, 10), (7, 14), (3, 10), (8, 13))
assert add_nested_tuples(((2, 4), (5, 6), (3, 10), (2, 11)), ((7, 8), (4, 10), (2, 2), (8, 4))) == ((9, 12), (9, 16), (5, 12), (10, 15))
assert add_nested_tuples(((3, 5), (6, 7), (4, 11), (3, 12)), ((8, 9), (5, 11), (3, 3), (9, 5))) == ((11, 14), (11, 18), (7, 14), (12, 17))