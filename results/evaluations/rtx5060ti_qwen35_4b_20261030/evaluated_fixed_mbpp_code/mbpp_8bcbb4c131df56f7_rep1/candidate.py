def tuple_exponentiation(base_tuple, exp):
    """
    Performs element-wise exponentiation on a tuple of numbers with a given exponent.
    
    Parameters:
        base_tuple (tuple): A tuple of numeric values.
        exp (int or float): The exponent to raise each element to.
        
    Returns:
        tuple: A new tuple where each element is raised to the power of 'exp'.
        
    Raises:
        TypeError: If inputs are not a tuple and an exponent respectively, or if elements in base_tuple are not numbers.
    """
    if not isinstance(base_tuple, tuple):
        raise TypeError("base_tuple must be a tuple.")
    
    if not isinstance(exp, (int, float)):
        raise TypeError("exp must be an integer or float.")
    
    return tuple(x ** exp for x in base_tuple)

assert find_exponentio((10, 4, 5, 6), (5, 6, 7, 5)) == (100000, 4096, 78125, 7776)
assert find_exponentio((11, 5, 6, 7), (6, 7, 8, 6)) == (1771561, 78125, 1679616, 117649)
assert find_exponentio((12, 6, 7, 8), (7, 8, 9, 7)) == (35831808, 1679616, 40353607, 2097152)