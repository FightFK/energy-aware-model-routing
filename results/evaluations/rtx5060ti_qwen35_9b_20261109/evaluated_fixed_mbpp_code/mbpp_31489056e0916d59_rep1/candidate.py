def last_digit_factorial_division(a, b):
    """
    Finds the last digit of (b! / a!) where a <= b.
    If a > b, returns 0 as division is undefined in this context for integers.
    
    Logic:
    b! / a! = product of numbers from (a+1) to b.
    We compute this product modulo 10.
    """
    if a > b:
        return 0
    
    # If the range includes enough consecutive numbers to form a multiple of 10,
    # the result will end in 0.
    # A sequence of 5 consecutive integers always contains a multiple of 5 and an even number.
    # So if (b - a + 1) >= 5, the product is divisible by 10.
    if b - a + 1 >= 5:
        return 0
    
    result = 1
    for i in range(a + 1, b + 1):
        result = (result * i) % 10
        
    return result

assert compute_Last_Digit(2,4) == 2
assert compute_Last_Digit(6,8) == 6
assert compute_Last_Digit(1,2) == 2