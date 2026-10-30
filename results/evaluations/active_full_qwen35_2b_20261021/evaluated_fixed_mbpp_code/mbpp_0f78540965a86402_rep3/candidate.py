def xor_tuples(*tuples):
    """
    Perform bitwise XOR operation across all input tuples element-wise.
    
    Parameters:
        *tuples: Variable number of tuples
    
    Returns:
        A tuple containing the result of XORing each corresponding element from all input tuples.
    """
    if not any(t is None for t in tuples):
        return tuple(a ^ b for a, b in zip(*tuples))
    else:
        raise ValueError("All inputs must be non-None")

assert bitwise_xor((10, 4, 6, 9), (5, 2, 3, 3)) == (15, 6, 5, 10)
assert bitwise_xor((11, 5, 7, 10), (6, 3, 4, 4)) == (13, 6, 3, 14)
assert bitwise_xor((12, 6, 8, 11), (7, 4, 5, 6)) == (11, 2, 13, 13)