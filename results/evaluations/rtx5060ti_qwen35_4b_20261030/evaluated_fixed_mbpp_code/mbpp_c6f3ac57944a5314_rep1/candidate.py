def decimal_to_binary(n):
    """Converts a non-negative integer from decimal to binary string."""
    if n == 0:
        return "0"
    
    binary = ""
    while n > 0:
        remainder = n % 2
        binary = str(remainder) + binary
        n = n // 2
    
    return binary

# Example usage:
# print(decimal_to_binary(10))  # Output: '1010'

assert decimal_To_Binary(10) == 1010
assert decimal_To_Binary(1) == 1
assert decimal_To_Binary(20) == 10100