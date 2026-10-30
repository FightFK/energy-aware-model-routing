def decimal_to_octal(n):
    """
    Convert a non-negative integer from decimal (base 10) to octal (base 8).
    
    Parameters:
        n (int): A non-negative integer in decimal base.
        
    Returns:
        int: The octal representation of the input number.
        
    Raises:
        ValueError: If the input is negative or not an integer.
    """
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    
    # Convert to base 8 using repeated division by 8 and collecting remainders
    result = []
    while n > 0:
        result.append(n % 8)
        n //= 8
    
    # Reverse the list to get the correct order (least significant first)
    return int("".join(reversed(result)), 8)

assert decimal_to_Octal(10) == 12
assert decimal_to_Octal(2) == 2
assert decimal_to_Octal(33) == 41