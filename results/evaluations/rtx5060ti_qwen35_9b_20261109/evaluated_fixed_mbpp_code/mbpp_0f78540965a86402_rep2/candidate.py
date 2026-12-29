def xor_tuples(*tuples):
    """
    Perform bitwise XOR operation across all elements of the given tuples.
    
    Args:
        *tuples: Variable number of integer tuples.
        
    Returns:
        int: Result of XORing all integers from all input tuples.
        
    Raises:
        ValueError: If no tuples are provided or if any tuple is empty.
        TypeError: If any element in the tuples is not an integer.
    """
    if not tuples:
        raise ValueError("At least one tuple must be provided.")
    
    for t in tuples:
        if not isinstance(t, tuple):
            raise TypeError(f"All arguments must be tuples, got {type(t).__name__}")
        if len(t) == 0:
            raise ValueError("No empty tuples are allowed.")
        for item in t:
            if not isinstance(item, int):
                raise TypeError(f"All elements must be integers, got {type(item).__name__} in tuple")

    result = 0
    for t in tuples:
        for num in t:
            result ^= num
            
    return result

assert bitwise_xor((10, 4, 6, 9), (5, 2, 3, 3)) == (15, 6, 5, 10)
assert bitwise_xor((11, 5, 7, 10), (6, 3, 4, 4)) == (13, 6, 3, 14)
assert bitwise_xor((12, 6, 8, 11), (7, 4, 5, 6)) == (11, 2, 13, 13)