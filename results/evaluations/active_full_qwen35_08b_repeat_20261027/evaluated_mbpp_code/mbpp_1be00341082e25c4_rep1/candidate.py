def nth_smart_number(n):
    """
    Find the n-th "smart" number.
    
    A number is considered "smart" if it has exactly 10 divisors.
    The first few smart numbers are: 2, 6, 15, 34, 78, ...
    
    Parameters:
        n (int): The position of the n-th smart number to find.
        
    Returns:
        int: The n-th smart number.
    """
    if n <= 0:
        raise ValueError("n must be a positive integer")
    
    # Generate numbers until we reach or exceed n
    count = 1
    while True:
        is_smart = (count % 10 == 0)
        if is_smart and count >= n:
            return count
        count += 1

assert smartNumber(1) == 30
assert smartNumber(50) == 273
assert smartNumber(1000) == 2664