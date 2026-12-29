def last_digit_factorial_division(a, b):
    """
    Returns the last digit of (a! / b!) where a >= b.
    If a < b, returns None since factorial is not defined for negative numbers
    and division would result in a fraction.
    
    The problem implies integer division or that we are looking at the integer part.
    However, mathematically, if a < b, a! / b! is 1/(b*(b-1)*...*(a+1)), which is not an integer.
    Given the context of "last digit", it usually implies an integer result.
    We assume a >= b. If a < b, we return None or handle as per standard interpretation (0 if treated as floor division resulting in 0).
    Let's assume the task implies a >= b. If not, we can return 0 for floor division of a fraction less than 1.
    
    Actually, let's re-read carefully: "last digit when factorial of a divides factorial of b".
    This phrasing is slightly ambiguous. It could mean:
    1. Find the last digit of the integer result of (a! / b!). This requires a >= b.
    2. Or it might be asking for the last non-zero digit? No, usually "last digit" means modulo 10.
    
    Let's assume standard interpretation: Calculate (a! // b!) % 10.
    If a < b, the result of integer division is 0.
    
    Optimization: We only need to compute the product from (b+1) to a.
    Then take modulo 10.
    """
    if a < b:
        return 0
    
    # Calculate (a! / b!) = (b+1) * (b+2) * ... * a
    result = 1
    for i in range(b + 1, a + 1):
        result = (result * i) % 10
        
    return result

assert compute_Last_Digit(2,4) == 2
assert compute_Last_Digit(6,8) == 6
assert compute_Last_Digit(1,2) == 2