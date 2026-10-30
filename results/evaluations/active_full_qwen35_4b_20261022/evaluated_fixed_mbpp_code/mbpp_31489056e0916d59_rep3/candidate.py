def last_digit_factorial_division(a, b):
    """
    Returns the last digit of (a! / b!) where a >= b.
    If a < b, returns None since factorial is not defined for negative numbers
    and division would result in a fraction.
    
    The problem implies integer division or modular arithmetic context.
    Since we need the last digit, we compute (a! * modInverse(b!)) % 10.
    However, if b! has factors of 2 or 5 that are not fully cancelled by a!,
    the result might not be an integer in standard math, but in competitive programming
    contexts like this, it usually implies we are looking at the last digit of the 
    integer part or assuming valid inputs where a! is divisible by b!.
    
    A more robust interpretation for "last digit" in modular arithmetic (mod 10)
    requires handling the fact that numbers ending in 0 cannot have modular inverses.
    
    Approach:
    1. If a < b, return None.
    2. Compute the product of integers from (b+1) to a. This is equivalent to a! / b!.
    3. Compute the last digit of this product modulo 10.
    
    Note: If the range (b+1) to a is empty (a == b), the result is 1.
    """
    if a < b:
        return None
    
    # Calculate the product of numbers from b+1 to a
    result = 1
    for i in range(b + 1, a + 1):
        result *= i
    
    return result % 10

assert compute_Last_Digit(2,4) == 2
assert compute_Last_Digit(6,8) == 6
assert compute_Last_Digit(1,2) == 2