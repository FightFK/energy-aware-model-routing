def is_binary_string(s):
    """
    Check if the input string is a binary string (consists only of '0' and '1').
    
    Parameters:
        s (str): The input string to check.
        
    Returns:
        bool: True if the string is binary, False otherwise.
    """
    return all(c in "01" for c in s)

assert check("01010101010") == "Yes"
assert check("name0") == "No"
assert check("101") == "Yes"