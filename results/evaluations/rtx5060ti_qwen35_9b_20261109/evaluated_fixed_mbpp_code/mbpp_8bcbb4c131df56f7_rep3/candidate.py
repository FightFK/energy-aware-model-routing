def tuple_exponentiate(base_tuple, exponent):
    """
    Raises each element in the base tuple to the given exponent.
    
    Parameters:
        base_tuple (tuple): The input tuple containing numeric elements.
        exponent (int or float): The power to raise each element to.
        
    Returns:
        tuple: A new tuple with each element raised to the specified exponent.
    """
    return tuple(pow(item, exponent) for item in base_tuple)

# Example usage:
# result = tuple_exponentiate((2, 3, 4), 2)  # Output: (4, 9, 16)

assert find_exponentio((10, 4, 5, 6), (5, 6, 7, 5)) == (100000, 4096, 78125, 7776)
assert find_exponentio((11, 5, 6, 7), (6, 7, 8, 6)) == (1771561, 78125, 1679616, 117649)
assert find_exponentio((12, 6, 7, 8), (7, 8, 9, 7)) == (35831808, 1679616, 40353607, 2097152)