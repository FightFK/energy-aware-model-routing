def is_undulating(n):
    """
    Check if a number is undulating.
    An undulating number has adjacent digits that alternate between increasing and decreasing.
    For example: 12345 (increasing), 54321 (decreasing), 12121 (up-down-up-down) are undulating.
    Numbers with repeated adjacent digits or non-alternating patterns are not undulating.
    
    Args:
        n (int): The number to check.
        
    Returns:
        bool: True if the number is undulating, False otherwise.
    """
    s = str(n)
    if len(s) < 2:
        return False
    
    # Check for repeated adjacent digits
    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:
            return False
    
    # Determine the direction of the first pair
    first_diff = int(s[1]) - int(s[0])
    
    # Check if all subsequent differences alternate sign
    for i in range(1, len(s) - 1):
        diff = int(s[i + 1]) - int(s[i])
        if (diff > 0) == (first_diff > 0):
            return False
        first_diff = diff
    
    return True

assert is_undulating("1212121") == True
assert is_undulating("1991") == False
assert is_undulating("121") == True