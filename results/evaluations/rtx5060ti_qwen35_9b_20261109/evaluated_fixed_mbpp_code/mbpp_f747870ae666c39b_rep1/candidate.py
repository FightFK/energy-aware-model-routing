def get_ascii_value(char):
    """
    Returns the ASCII value of a single character.
    
    Args:
        char (str): A single character string.
        
    Returns:
        int: The ASCII value of the character.
        
    Raises:
        ValueError: If the input is not a single character or is empty.
        TypeError: If the input is not a string.
    """
    if not isinstance(char, str):
        raise TypeError("Input must be a string.")
    
    if len(char) != 1:
        raise ValueError("Input must be a single character.")
    
    return ord(char)

assert ascii_value('A')==65
assert ascii_value('R')==82
assert ascii_value('S')==83