def decimal_to_binary(n):
    """
    Convert a non-negative integer n (in decimal) to its binary representation.
    
    Parameters:
        n (int): A non-negative integer.
        
    Returns:
        str: The binary representation of n as a string.
        
    Raises:
        ValueError: If n is negative or not an integer.
    """
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    
    # Convert to binary using bit manipulation
    return bin(n)[2:]

assert decimal_To_Binary(10) == 1010
assert decimal_To_Binary(1) == 1
assert decimal_To_Binary(20) == 10100