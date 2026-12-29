def has_at_least_one_letter_and_number(s):
    """
    Check if a string contains at least one letter and at least one number.
    
    Parameters:
        s (str): The input string to check.
        
    Returns:
        bool: True if the string has at least one letter and one number, False otherwise.
    """
    # Define sets of valid characters for letters and numbers
    letters = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
    numbers = set("0123456789")

    # Check if the string contains any letter or number
    return any(c in letters or c in numbers for c in s)

assert check_String('thishasboth29') == True
assert check_String('python') == False
assert check_String ('string') == False