def multiply(a, b):
    """Multiply two tuples element-wise."""
    return tuple(x * y for x, y in zip(a, b))

# Example usage:
if __name__ == "__main__":
    a = (1, 2, 3)
    b = (4, 5, 6)
    result = multiply(a, b)
    print(result)

assert find_exponentio((10, 4, 5, 6), (5, 6, 7, 5)) == (100000, 4096, 78125, 7776)
assert find_exponentio((11, 5, 6, 7), (6, 7, 8, 6)) == (1771561, 78125, 1679616, 117649)
assert find_exponentio((12, 6, 7, 8), (7, 8, 9, 7)) == (35831808, 1679616, 40353607, 2097152)