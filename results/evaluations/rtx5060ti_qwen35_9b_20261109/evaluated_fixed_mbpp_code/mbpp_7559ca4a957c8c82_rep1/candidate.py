def octal_to_decimal(octal_str):
    """
    Converts an octal number (string) to its decimal equivalent.
    
    Args:
        octal_str (str): A string representing an octal number (e.g., "17", "0o12").
        
    Returns:
        int: The decimal representation of the octal number.
        
    Raises:
        ValueError: If the input contains invalid characters for an octal number.
    """
    # Remove leading '0o' or '0O' if present to handle standard Python notation
    if octal_str.lower().startswith('0o'):
        octal_str = octal_str[2:]
    
    # Validate that the string contains only valid octal digits (0-7)
    if not all(c in '01234567' for c in octal_str):
        raise ValueError(f"Invalid octal number: {octal_str}. Only digits 0-7 are allowed.")
    
    # Convert to integer using base 8
    return int(octal_str, 8)

assert octal_To_Decimal(25) == 21
assert octal_To_Decimal(30) == 24
assert octal_To_Decimal(40) == 32