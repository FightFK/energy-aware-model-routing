def get_last_digit(n):
    """Return the last digit of a non-negative integer n."""
    return n % 10

# Example usage:
if __name__ == "__main__":
    print(get_last_digit(12345))   # Output: 5
    print(get_last_digit(987654321))  # Output: 1

assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0