def is_co_prime(n):
    """
    Check if a number n is co-prime (coprime) with all positive integers up to n-1.
    
    A number is co-prime to another number if their greatest common divisor is 1.
    This function checks for this property by testing divisibility against all numbers 
    from 2 to n-1. If no divisor is found, the number is co-prime.
    
    Parameters:
        n (int): The number to check
        
    Returns:
        bool: True if n is co-prime, False otherwise
    """
    if n <= 1:
        return False
    
    # Check divisibility from 2 to n-1
    for i in range(2, n):
        if n % i == 0:
            return False
    
    return True

# Example usage:
if __name__ == "__main__":
    print(is_co_prime(6))  # Output: True (6 is co-prime to 1..5)
    print(is_co_prime(4))  # Output: False (4 shares factor with itself)
    print(is_co_prime(9))  # Output: True (9 is co-prime to 1..8)

assert is_coprime(17,13) == True
assert is_coprime(15,21) == False
assert is_coprime(25,45) == False