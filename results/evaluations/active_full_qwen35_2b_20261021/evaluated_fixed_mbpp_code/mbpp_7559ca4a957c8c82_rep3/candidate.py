def octal_to_decimal(octal_str):
    """Convert an octal string to its decimal integer representation."""
    if not isinstance(octal_str, str) or not all(c in '01234567' for c in octal_str):
        raise ValueError("Input must be a valid non-negative octal number.")
    
    return int(octal_str, 8)

assert octal_To_Decimal(25) == 21
assert octal_To_Decimal(30) == 24
assert octal_To_Decimal(40) == 32