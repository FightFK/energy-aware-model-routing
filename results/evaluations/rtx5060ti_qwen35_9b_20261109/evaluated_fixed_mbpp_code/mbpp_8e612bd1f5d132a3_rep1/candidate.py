def is_coprime(a, b):
    """
    Check if two numbers are co-prime (i.e., their greatest common divisor is 1).
    
    Args:
        a (int): First integer.
        b (int): Second integer.
        
    Returns:
        bool: True if a and b are co-prime, False otherwise.
    """
    def gcd(x, y):
        while y:
            x, y = y, x % y
        return x
    
    return gcd(a, b) == 1

assert is_coprime(17,13) == True
assert is_coprime(15,21) == False
assert is_coprime(25,45) == False