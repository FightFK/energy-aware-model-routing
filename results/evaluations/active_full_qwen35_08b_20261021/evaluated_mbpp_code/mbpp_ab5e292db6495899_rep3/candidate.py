def find_highest_power_of_two(n):
    """
    Find the highest power of 2 that is less than or equal to n.
    
    Parameters:
        n (int): A non-negative integer
    
    Returns:
        int: The highest power of 2 <= n
    
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    
    # Handle edge case where n is 0 or 1
    if n == 0 or n == 1:
        return 1
    
    # Find the highest power of 2 by repeatedly dividing by 2 until odd
    result = 1
    while result <= n:
        result *= 2
    
    return result

assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32