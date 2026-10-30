```python
def last_digit_factorial_div(b):
    """
    Find the last non-zero digit of n! / m! where n = b and m = a.
    
    This function computes the last digit of (b! / a!) after removing all factors of 10.
    It uses modular arithmetic properties to compute this efficiently.
    
    Parameters:
        b (int): The upper bound for factorial calculation
        a (int): The lower bound for factorial calculation
    
    Returns:
        int: The last non-zero digit of b! / a!
    """
    if a > b:
        return 0  # No division possible or result is 0

    def last_nonzero_digit(n):
        """Compute the last non-zero digit of n!"""
        if n <= 1:
            return 1
        
        # Precompute powers of 5 and their contributions to remove factors of 2
        # We'll use a simplified approach based on properties of factorial modulo 10
        
        result = 1
        for i in range(2, n + 1):
            # Multiply by i, then divide out all factors of 2 and 5
            while i % 2 == 0:
                result = (result * (i // 2)) % 10
                i //= 2
            while i % 5 == 0:
                result = (result * (i // 5)) % 10
                i //= 5
            # Multiply by the remaining part of i
            result = (result * (i % 10)) % 10
        
        return result

    def last_nonzero_digit_factorial(n):
        """Compute the last non-zero digit of n! using dynamic programming"""
        if n <= 1:
            return 1
        
        # Precompute factorials modulo 10, keeping track of factors of 2 and 5 separately
        fact = [1] * (n + 1)
        f2 = [0] * (n + 1)  # Count of factors of 2
        f5 = [0] * (n + 1)  # Count of factors of 5
        
        for i in range(2, n + 1):
            fact[i] = (fact[i-1] * i) % 10

assert compute_Last_Digit(2,4) == 2
assert compute_Last_Digit(6,8) == 6
assert compute_Last_Digit(1,2) == 2