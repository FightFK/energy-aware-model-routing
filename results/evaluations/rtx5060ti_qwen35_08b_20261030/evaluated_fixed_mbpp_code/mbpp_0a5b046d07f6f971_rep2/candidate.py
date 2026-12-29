def get_ascii_value(s):
    """
    Calculate the sum of ASCII values of all characters in the input string s.
    
    Parameters:
        s (str): The input string containing ASCII characters.
        
    Returns:
        int: The total ASCII value of all characters in s.
        
    Raises:
        ValueError: If the input is not a string.
    """
    if not isinstance(s, str):
        raise ValueError("Input must be a string.")
    
    return sum(ord(c) for c in s)

assert ascii_value_string("python")==112
assert ascii_value_string("Program")==80
assert ascii_value_string("Language")==76