def int_from_binary_tuple(t):
    """Convert a binary tuple to an integer."""
    return int("".join(map(str, t)), 2)

assert binary_to_integer((1, 1, 0, 1, 0, 0, 1)) == '105'
assert binary_to_integer((0, 1, 1, 0, 0, 1, 0, 1)) == '101'
assert binary_to_integer((1, 1, 0, 1, 0, 1)) == '53'