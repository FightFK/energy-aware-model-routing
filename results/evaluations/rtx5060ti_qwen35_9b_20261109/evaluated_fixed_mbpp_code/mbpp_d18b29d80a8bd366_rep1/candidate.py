def binary_tuple_to_int(binary_tuple):
    """
    Converts a tuple of 0s and 1s representing a binary number to an integer.
    
    Args:
        binary_tuple (tuple): A tuple containing only integers 0 or 1, 
                              where the first element is the most significant bit.
    
    Returns:
        int: The integer value represented by the binary tuple.
    
    Raises:
        ValueError: If the input contains values other than 0 or 1.
    """
    if not all(bit in (0, 1) for bit in binary_tuple):
        raise ValueError("Tuple must contain only 0s and 1s.")
    
    return int(''.join(map(str, binary_tuple)), 2)

assert binary_to_integer((1, 1, 0, 1, 0, 0, 1)) == '105'
assert binary_to_integer((0, 1, 1, 0, 0, 1, 0, 1)) == '101'
assert binary_to_integer((1, 1, 0, 1, 0, 1)) == '53'