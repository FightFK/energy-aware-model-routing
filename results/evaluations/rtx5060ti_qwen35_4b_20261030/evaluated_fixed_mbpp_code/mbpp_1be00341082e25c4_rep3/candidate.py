def nth_smart_number(n):
    """
    Finds the n'th smart number.
    
    A smart number is defined as a positive integer that contains 
    only digits 1, 2, and 3. The sequence starts: 1, 2, 3, 11, 12, 13, 21, ...
    
    This function generates the n'th such number by treating it as a base-3 
    representation where digits 1, 2, 3 correspond to base-3 digits 0, 1, 2.
    
    Parameters:
        n (int): The position of the smart number (1-indexed).
        
    Returns:
        int: The n'th smart number.
    """
    if n <= 0:
        raise ValueError("n must be a positive integer")
    
    # Convert n to base-3, then map digits 0->1, 1->2, 2->3
    result = []
    temp_n = n - 1  # Adjust for 0-indexing in base conversion
    
    while temp_n > 0:
        digit = temp_n % 3
        temp_n //= 3
        result.append(str(digit + 1))  # Map 0->1, 1->2, 2->3
    
    return int("".join(reversed(result)))

assert smartNumber(1) == 30
assert smartNumber(50) == 273
assert smartNumber(1000) == 2664