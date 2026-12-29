def multiply(a, b):
    if b == 0:
        return 0
    
    # Handle negative numbers
    negative_result = (a < 0) != (b < 0)
    
    a, b = abs(a), abs(b)
    
    result = 0
    while b > 0:
        if b % 2 == 1:
            result += a
        a <<= 1
        b >>= 1
    
    return -result if negative_result else result

assert multiply_int(10,20)==200
assert multiply_int(5,10)==50
assert multiply_int(4,8)==32