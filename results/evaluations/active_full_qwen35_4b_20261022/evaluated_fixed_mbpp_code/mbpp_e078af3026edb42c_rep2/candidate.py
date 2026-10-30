def decimal_to_octal(n):
    """Converts a decimal integer to its octal representation as a string."""
    if n == 0:
        return "0"
    
    negative = n < 0
    n = abs(n)
    
    octal_digits = []
    while n > 0:
        remainder = n % 8
        octal_digits.append(str(remainder))
        n //= 8
    
    octal_string = ''.join(reversed(octal_digits))
    
    if negative:
        octal_string = '-' + octal_string
    
    return octal_string

# Example usage:
# print(decimal_to_octal(10))   # Output: '12'
# print(decimal_to_octal(-64))  # Output: '-100'

assert decimal_to_Octal(10) == 12
assert decimal_to_Octal(2) == 2
assert decimal_to_Octal(33) == 41