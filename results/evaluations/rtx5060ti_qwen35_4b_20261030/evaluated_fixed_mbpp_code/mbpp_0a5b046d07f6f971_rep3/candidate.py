def find_total_ascii_value(s: str) -> int:
    """
    Returns the sum of ASCII values of all characters in the input string.
    
    Args:
        s (str): The input string.
        
    Returns:
        int: Sum of ASCII values of all characters in the string.
    """
    return sum(ord(char) for char in s)

assert ascii_value_string("python")==112
assert ascii_value_string("Program")==80
assert ascii_value_string("Language")==76