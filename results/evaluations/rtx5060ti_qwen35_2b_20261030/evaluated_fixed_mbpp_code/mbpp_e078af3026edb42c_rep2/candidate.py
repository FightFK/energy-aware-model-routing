def decimal_to_octal(n):
    if n == 0:
        return "0"
    octal_digits = []
    while n > 0:
        octal_digits.append(str(n % 8))
        n //= 8
    return ''.join(reversed(octal_digits))

assert decimal_to_Octal(10) == 12
assert decimal_to_Octal(2) == 2
assert decimal_to_Octal(33) == 41