def multiply(a, b):
    if a == 0 or b == 0:
        return 0
    
    # Use absolute values for sign handling
    sign = -1 if (a < 0 and b > 0) or (a > 0 and b < 0) else 1
    
    # Convert to positive integers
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