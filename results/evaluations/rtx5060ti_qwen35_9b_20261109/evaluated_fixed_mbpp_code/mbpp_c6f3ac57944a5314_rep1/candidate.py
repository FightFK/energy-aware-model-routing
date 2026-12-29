def decimal_to_binary(n):
    if n == 0:
        return "0"
    
    is_negative = n < 0
    n = abs(n)
    
    binary_digits = []
    while n > 0:
        binary_digits.append(str(n % 2))
        n //= 2
    
    binary_string = ''.join(reversed(binary_digits))
    
    if is_negative:
        return '-' + binary_string
    
    return binary_string

assert decimal_To_Binary(10) == 1010
assert decimal_To_Binary(1) == 1
assert decimal_To_Binary(20) == 10100