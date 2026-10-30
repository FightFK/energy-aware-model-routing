def bitwise_xor_tuples(tuples_list):
    """
    Performs bitwise XOR operation across a list of tuples containing integers.
    
    Args:
        tuples_list (list of tuple): List of tuples where each element is an integer.
        
    Returns:
        int: The result of the bitwise XOR operation across all elements in the tuples.
        
    Raises:
        ValueError: If any element in the tuples is not an integer or if the list is empty.
    """
    if not tuples_list:
        raise ValueError("Input list cannot be empty.")
    
    # Flatten the list of tuples into a single list of integers
    flattened = []
    for tup in tuples_list:
        if not isinstance(tup, tuple):
            raise TypeError(f"All elements must be tuples. Got {type(tup)} instead.")
        for item in tup:
            if not isinstance(item, int) or isinstance(item, bool):
                raise TypeError(f"All elements must be integers. Got {type(item)} instead.")
            flattened.append(item)
    
    # Perform bitwise XOR across all integers
    result = 0
    for num in flattened:
        result ^= num
        
    return result

assert bitwise_xor((10, 4, 6, 9), (5, 2, 3, 3)) == (15, 6, 5, 10)
assert bitwise_xor((11, 5, 7, 10), (6, 3, 4, 4)) == (13, 6, 3, 14)
assert bitwise_xor((12, 6, 8, 11), (7, 4, 5, 6)) == (11, 2, 13, 13)