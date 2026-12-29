def get_last_digit(n):
    """Returns the last digit of a given integer."""
    return abs(n) % 10

assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0