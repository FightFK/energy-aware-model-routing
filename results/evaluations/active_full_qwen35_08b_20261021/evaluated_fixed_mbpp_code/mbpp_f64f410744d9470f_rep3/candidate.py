def is_even(n):
    """Check if a number is even or odd."""
    return n % 2 == 0

if __name__ == "__main__":
    # Example usage:
    print(is_even(10))   # True
    print(is_even(5))    # False
    print(is_even(-3))   # False

assert find_Parity(12) == "Even Parity"
assert find_Parity(7) == "Odd Parity"
assert find_Parity(10) == "Even Parity"