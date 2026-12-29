def total_ascii_value(s):
    """
    Calculate the sum of ASCII values of all characters in the given string.

    Args:
        s (str): The input string.

    Returns:
        int: The sum of ASCII values of all characters in the string.
    """
    return sum(ord(c) for c in s)

assert ascii_value_string("python")==112
assert ascii_value_string("Program")==80
assert ascii_value_string("Language")==76