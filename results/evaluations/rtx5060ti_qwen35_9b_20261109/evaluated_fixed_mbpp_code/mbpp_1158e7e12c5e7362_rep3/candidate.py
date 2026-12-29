def find_common_divisors(a, b):
    """
    Returns a list of all common divisors for two integers a and b.
    
    Args:
        a (int): First integer.
        b (int): Second integer.
        
    Returns:
        List[int]: Sorted list of common divisors.
    """
    if a == 0 and b == 0:
        return [0]
    if a == 0 or b == 0:
        return []
    
    # Ensure positive for calculation
    a, b = abs(a), abs(b)
    
    # Find GCD using Euclidean algorithm
    while b:
        a, b = b, a % b
    gcd_val = a
    
    # Find all divisors of the GCD
    common_divs = []
    for i in range(1, int(gcd_val ** 0.5) + 1):
        if gcd_val % i == 0:
            common_divs.append(i)
            if i != gcd_val // i:
                common_divs.append(gcd_val // i)
    
    return sorted(common_divs)

assert num_comm_div(2,4) == 2
assert num_comm_div(2,8) == 2
assert num_comm_div(12,24) == 6