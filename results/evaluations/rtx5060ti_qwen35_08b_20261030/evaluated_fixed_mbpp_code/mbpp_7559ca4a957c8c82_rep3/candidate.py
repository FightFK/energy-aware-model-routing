def oct_to_dec(octal_str):
    """Convert an octal string to its decimal equivalent."""
    result = 0
    for digit in reversed(octal_str):
        value = int(digit, 8)
        result += value * (2 ** (len(octal_str) - 1 - len(digit)))
    return result

# Example usage:
if __name__ == "__main__":
    print(oct_to_dec("75"))  # Output: 63

assert octal_To_Decimal(25) == 21
assert octal_To_Decimal(30) == 24
assert octal_To_Decimal(40) == 32