def nth_carol_number(n):
    """
    Returns the n-th Carol number.
    
    A Carol number is a number of the form C_n = (2^n - 1)^2 - 2, for n >= 2.
    The sequence starts at index 2: C_2, C_3, C_4, ...
    
    Parameters:
        n (int): The index in the Carol number sequence (must be >= 2).
        
    Returns:
        int: The n-th Carol number.
        
    Raises:
        ValueError: If n is less than 2.
    """
    if n < 2:
        raise ValueError("n must be greater than or equal to 2")
    
    return (2 ** n - 1) ** 2 - 2

assert get_carol(2) == 7
assert get_carol(4) == 223
assert get_carol(5) == 959