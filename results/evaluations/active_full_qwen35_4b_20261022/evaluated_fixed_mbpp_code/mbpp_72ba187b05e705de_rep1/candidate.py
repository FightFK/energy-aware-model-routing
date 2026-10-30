def is_binary_string(s: str) -> bool:
    """
    Check whether the given string is a binary string (contains only '0' and '1').
    
    Args:
        s (str): The input string to check.
        
    Returns:
        bool: True if the string contains only '0' and '1', False otherwise.
    """
    return all(char in '01' for char in s)

assert check("01010101010") == "Yes"
assert check("name0") == "No"
assert check("101") == "Yes"