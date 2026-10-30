def is_binary_string(s):
    """Check if the input string contains only '0' and '1' characters."""
    return all(c in '01' for c in s)

assert check("01010101010") == "Yes"
assert check("name0") == "No"
assert check("101") == "Yes"