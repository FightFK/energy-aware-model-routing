def tuple_exponentiation(base, exp):
    """
    Perform exponentiation of base with exp as an integer.
    
    Parameters:
    base (tuple): The base tuple
    exp (int): The exponent
    
    Returns:
    tuple: The result of raising base to the power of exp
    """
    if not isinstance(exp, int) or exp < 0:
        raise ValueError("Exponent must be a non-negative integer")
    
    result = []
    for _ in range(exp):
        result.append(base)
        base = tuple(base)
    
    return tuple(result)

assert find_exponentio((10, 4, 5, 6), (5, 6, 7, 5)) == (100000, 4096, 78125, 7776)
assert find_exponentio((11, 5, 6, 7), (6, 7, 8, 6)) == (1771561, 78125, 1679616, 117649)
assert find_exponentio((12, 6, 7, 8), (7, 8, 9, 7)) == (35831808, 1679616, 40353607, 2097152)