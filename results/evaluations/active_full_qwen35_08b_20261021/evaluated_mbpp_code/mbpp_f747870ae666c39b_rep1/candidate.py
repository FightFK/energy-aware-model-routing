def get_ascii_value(char):
    """
    Returns the ASCII value of a given character.
    
    Parameters:
        char (str): A single string containing a single character.
        
    Returns:
        int: The ASCII value of the character, or 0 if the input is invalid.
    """
    try:
        return ord(char)
    except ValueError:
        return 0

assert ascii_value('A')==65
assert ascii_value('R')==82
assert ascii_value('S')==83