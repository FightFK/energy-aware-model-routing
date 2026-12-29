def binary_to_decimal(binary_str):
    """Convert a binary string to its decimal integer value."""
    if not binary_str:
        raise ValueError("Input cannot be empty")
    
    # Handle negative numbers by checking for a minus sign
    if binary_str.startswith('-'):
        return -binary_str[1:].zfill(len(binary_str))
    
    # Convert binary string to integer
    return int(binary_str, 2)

assert binary_to_decimal(100) == 4
assert binary_to_decimal(1011) == 11
assert binary_to_decimal(1101101) == 109