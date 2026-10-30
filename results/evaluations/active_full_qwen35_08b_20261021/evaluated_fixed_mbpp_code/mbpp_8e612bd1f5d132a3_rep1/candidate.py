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
    
    # Check divisibility from 2 up to sqrt(n)
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    
    return True

# Example usage:
if __name__ == "__main__":
    test_numbers = [6, 9, 14, 15, 21, 27]
    for num in test_numbers:
        print(f"{num} is co-prime: {is_co_prime(num)}")

assert is_coprime(17,13) == True
assert is_coprime(15,21) == False
assert is_coprime(25,45) == False