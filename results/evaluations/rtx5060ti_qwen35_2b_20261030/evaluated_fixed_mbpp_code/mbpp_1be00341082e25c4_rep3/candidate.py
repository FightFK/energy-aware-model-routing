def nth_smart_number(n):
    """
    Find the nth 'smart' number.
    
    A smart number is defined as a positive integer that has at least one 
    divisor d such that d^2 divides the number (i.e., it's divisible by a perfect square).
    This includes all perfect squares, multiples of 4, multiples of 9, etc.
    
    Args:
        n (int): The position of the smart number to find (1-indexed)
        
    Returns:
        int: The nth smart number
        
    Raises:
        ValueError: If n is not a positive integer
    """
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer")
    
    count = 0
    num = 1
    
    while count < n:
        # Check if current number has at least one square divisor
        is_smart = False
        for i in range(1, int(num**0.5) + 1):
            if num % (i * i) == 0:
                is_smart = True
                break
        
        if is_smart:
            count += 1
            num += 1
    
    return num - 1

assert smartNumber(1) == 30
assert smartNumber(50) == 273
assert smartNumber(1000) == 2664