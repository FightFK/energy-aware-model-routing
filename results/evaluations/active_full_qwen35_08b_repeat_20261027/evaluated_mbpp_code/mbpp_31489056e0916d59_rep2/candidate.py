def get_last_digit_factorial(n, m):
    """
    Returns the last digit (mod 10) of n! / m!.
    
    This is equivalent to finding (n! * inv(m!)) % 10, where inv(m!) is the modular multiplicative inverse of m! modulo 10.
    Since we are working with integers and only need the last digit, we can compute:
      result = (n! * pow(m!, -1, 10)) % 10
    
    However, a more direct approach using properties of factorials is better:
      n! / m! = product_{i=m+1}^{n} i.
      We need to compute this product modulo 10.
    
    Since we only care about the last digit, and division in modular arithmetic requires inverses,
    we can use the fact that for any integer k, k! is divisible by k (for k >= 1).
    Thus, n! / m! = (n * (n-1) * ... * (m+1)) % 10.
    
    We compute this product modulo 10. Note that we must handle the case where m > n (result is 0).
    Otherwise, we multiply numbers from m+1 to n modulo 10.
    
    Special case: if m > n, then n! / m! = 0 because there are no factors in the range [m+1, n].
    So return 0.
    
    If m <= n, compute product_{i=m+1}^{n} i % 10.
    """
    if m > n:
        return 0
    
    # Compute product of numbers from m+1 to n modulo 10
    result = 1
    for i in range(m + 1, n + 1):
        result = (result * i) % 10
    
    return result

assert compute_Last_Digit(2,4) == 2
assert compute_Last_Digit(6,8) == 6
assert compute_Last_Digit(1,2) == 2