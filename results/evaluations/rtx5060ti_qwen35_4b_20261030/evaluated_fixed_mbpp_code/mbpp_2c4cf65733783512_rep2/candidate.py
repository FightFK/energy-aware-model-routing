def remove_char(s, char):
    """
    Removes all occurrences of a specified character from a string.
    
    Parameters:
        s (str): The input string.
        char (str): The character to remove (should be a single character).
        
    Returns:
        str: A new string with the specified character removed.
    """
    return s.replace(char, '')

assert remove_Char("aba",'a') == "b"
assert remove_Char("toggle",'g') == "tole"
assert remove_Char("aabbc",'b') == "aac"