def carol_number(n):
    """
    Returns the nth carol number (1-indexed).
    
    The carol numbers are defined as:
    1, 2, 4, 8, 16, 32, 64, ...
    
    This is a geometric progression with first term 1 and common ratio 2.
    Formula: carol_number(n) = 2^(n-1)
    
    Parameters:
        n (int): The position in the sequence (must be >= 1)
    
    Returns:
        int: The nth carol number
    
    Raises:
        ValueError: If n is not a positive integer
    """
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer")
    
    return 2 ** (n - 1)


# Example usage:
# print(carol_number(1))   # Output: 1
# print(carol_number(7))   # Output: 64

assert get_carol(2) == 7
assert get_carol(4) == 223
assert get_carol(5) == 959