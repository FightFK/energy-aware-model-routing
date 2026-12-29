def count_char_occurrence(s: str, char: str) -> int:
    """
    Counts the number of occurrences of a specific character in a string.

    Args:
        s (str): The input string to search within.
        char (str): The character to count (should be a single character).

    Returns:
        int: The number of times the character appears in the string.
    """
    if len(char) != 1:
        raise ValueError("The 'char' argument must be a single character.")
    
    return s.count(char)

assert count("abcc","c") == 2
assert count("ababca","a") == 3
assert count("mnmm0pm","m") == 4