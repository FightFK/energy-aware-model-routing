def nth_carol_number(n):
    """
    Find the n-th carol number.
    
    Carols are defined as follows:
    - 1st: 1
    - 2nd: 3
    - 3rd: 6
    - ...
    - kth: 2^(k-1) + 1
    
    This is the standard definition of carol numbers.
    
    Parameters:
        n (int): The position in the sequence (1-indexed).
    
    Returns:
        int: The nth carol number.
    """
    if n <= 0:
        raise ValueError("n must be a positive integer")
    
    # Calculate 2^(n-1) + 1
    return 2 ** (n - 1) + 1

assert get_carol(2) == 7
assert get_carol(4) == 223
assert get_carol(5) == 959