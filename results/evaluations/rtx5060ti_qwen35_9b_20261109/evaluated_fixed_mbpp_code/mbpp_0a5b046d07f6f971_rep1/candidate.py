def total_ascii_value(s: str) -> int:
    """
    Calculate the sum of ASCII values of all characters in the given string.
    
    Args:
        s (str): The input string.
        
    Returns:
        int: The sum of ASCII values of all characters.
    """
    return sum(ord(char) for char in s)

assert ascii_value_string("python")==112
assert ascii_value_string("Program")==80
assert ascii_value_string("Language")==76