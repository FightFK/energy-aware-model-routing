def xor_tuples(*tuples):
    """
    Perform bitwise XOR operation across all provided tuples.
    
    Parameters:
        *tuples (tuple): Variable number of tuples to process.
        
    Returns:
        tuple: A single tuple containing the result of XORing all elements in the input tuples.
    """
    # Convert each tuple to a list for element-wise processing
    result = []
    for t in tuples:
        result.extend(t)
    
    # Perform XOR operation on the combined list
    return tuple(x ^ y for x, y in zip(*result))

assert bitwise_xor((10, 4, 6, 9), (5, 2, 3, 3)) == (15, 6, 5, 10)
assert bitwise_xor((11, 5, 7, 10), (6, 3, 4, 4)) == (13, 6, 3, 14)
assert bitwise_xor((12, 6, 8, 11), (7, 4, 5, 6)) == (11, 2, 13, 13)