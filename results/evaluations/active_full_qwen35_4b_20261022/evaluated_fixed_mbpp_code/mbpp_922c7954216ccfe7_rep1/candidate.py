def multiply(a, b):
    """
    Multiplies two integers without using the * operator.
    
    Args:
        a (int): First integer
        b (int): Second integer
    
    Returns:
        int: Product of a and b
    """
    # Handle negative numbers by working with absolute values
    sign = -1 if (a < 0) ^ (b < 0) else 1
    a, b = abs(a), abs(b)
    
    result = 0
    
    while b > 0:
        if b % 2 == 1:
            result += a
        a *= 2
        b //= 2
    
    return sign * result

assert multiply_int(10,20)==200
assert multiply_int(5,10)==50
assert multiply_int(4,8)==32