def binary_to_decimal(binary_str):
    """Convert a binary string to its decimal equivalent."""
    if not binary_str or binary_str[0] != '1':
        raise ValueError("Binary string must start with '1'")
    
    result = 0
    for digit in reversed(binary_str):
        if digit == '0':
            continue
        result = (result << 1) | int(digit, 2)
    
    return result

# Example usage:
if __name__ == "__main__":
    print(binary_to_decimal("101"))   # Output: 5
    print(binary_to_decimal("110"))   # Output: 6
    print(binary_to_decimal("1"))     # Output: 1

assert binary_to_decimal(100) == 4
assert binary_to_decimal(1011) == 11
assert binary_to_decimal(1101101) == 109