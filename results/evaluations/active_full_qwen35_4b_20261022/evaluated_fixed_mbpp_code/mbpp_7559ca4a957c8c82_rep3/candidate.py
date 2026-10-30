def octal_to_decimal(octal_str):
    """
    Converts an octal number (as a string) to its decimal equivalent.
    
    Parameters:
        octal_str (str): A string representing an octal number (digits 0-7).
        
    Returns:
        int: The decimal representation of the octal number.
        
    Raises:
        ValueError: If the input contains invalid characters for an octal number.
    """
    if not octal_str:
        return 0
    
    # Validate that all characters are valid octal digits (0-7)
    if any(c < '0' or c > '7' for c in octal_str):
        raise ValueError("Invalid octal number: contains non-octal digits.")
    
    return int(octal_str, 8)

assert octal_To_Decimal(25) == 21
assert octal_To_Decimal(30) == 24
assert octal_To_Decimal(40) == 32