def binary_to_decimal(binary_str):
    """
    Converts a binary string to its decimal equivalent.
    
    Args:
        binary_str (str): A string representing a binary number (e.g., '1011').
        
    Returns:
        int: The decimal equivalent of the binary number.
        
    Raises:
        ValueError: If the input contains characters other than '0' or '1'.
    """
    if not all(c in '01' for c in binary_str):
        raise ValueError("Input must be a valid binary string containing only '0' and '1'.")
    
    return int(binary_str, 2)

assert binary_to_decimal(100) == 4
assert binary_to_decimal(1011) == 11
assert binary_to_decimal(1101101) == 109