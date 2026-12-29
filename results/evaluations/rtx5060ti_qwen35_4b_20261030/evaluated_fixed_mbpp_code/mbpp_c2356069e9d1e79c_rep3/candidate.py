def binary_to_decimal(binary_string):
    """
    Converts a binary string (e.g., '1011') to its decimal equivalent.
    
    Args:
        binary_string (str): A string representing a binary number.
        
    Returns:
        int: The decimal equivalent of the binary number.
    """
    return int(binary_string, 2)

assert binary_to_decimal(100) == 4
assert binary_to_decimal(1011) == 11
assert binary_to_decimal(1101101) == 109