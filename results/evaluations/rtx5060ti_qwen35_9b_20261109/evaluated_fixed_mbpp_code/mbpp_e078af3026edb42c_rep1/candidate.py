def decimal_to_octal(n):
    """
    Converts a decimal integer to its octal representation as a string.
    
    Args:
        n (int): The decimal number to convert. Can be positive, negative, or zero.
        
    Returns:
        str: The octal representation of the input number.
    """
    if n == 0:
        return "0"
    
    is_negative = n < 0
    n = abs(n)
    
    octal_digits = []
    while n > 0:
        remainder = n % 8
        octal_digits.append(str(remainder))
        n //= 8
    
    # Digits are collected in reverse order
    octal_str = "".join(reversed(octal_digits))
    
    if is_negative:
        return "-" + octal_str
    
    return octal_str

assert decimal_to_Octal(10) == 12
assert decimal_to_Octal(2) == 2
assert decimal_to_Octal(33) == 41