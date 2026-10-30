def count_char_occurrence(s: str, char: str) -> int:
    """
    Counts the occurrence of a given character in a string.
    
    Parameters:
        s (str): The input string.
        char (str): The character to count.
        
    Returns:
        int: The number of times the character appears in the string.
    """
    return s.count(char)

assert count("abcc","c") == 2
assert count("ababca","a") == 3
assert count("mnmm0pm","m") == 4