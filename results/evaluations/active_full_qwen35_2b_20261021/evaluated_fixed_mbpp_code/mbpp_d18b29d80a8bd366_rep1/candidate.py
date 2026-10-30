def binary_to_int(binary_tuple):
    """Convert a binary tuple to an integer."""
    return int(binary_tuple, 2)

assert binary_to_integer((1, 1, 0, 1, 0, 0, 1)) == '105'
assert binary_to_integer((0, 1, 1, 0, 0, 1, 0, 1)) == '101'
assert binary_to_integer((1, 1, 0, 1, 0, 1)) == '53'