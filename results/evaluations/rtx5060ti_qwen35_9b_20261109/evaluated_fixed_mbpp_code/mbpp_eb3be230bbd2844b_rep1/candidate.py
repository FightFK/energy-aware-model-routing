def has_letter_and_number(s):
    """
    Check if the string contains at least one letter and one number.
    
    Args:
        s (str): The input string to check.
        
    Returns:
        bool: True if the string has at least one letter and one number, False otherwise.
    """
    has_letter = any(c.isalpha() for c in s)
    has_number = any(c.isdigit() for c in s)
    return has_letter and has_number

assert check_String('thishasboth29') == True
assert check_String('python') == False
assert check_String ('string') == False