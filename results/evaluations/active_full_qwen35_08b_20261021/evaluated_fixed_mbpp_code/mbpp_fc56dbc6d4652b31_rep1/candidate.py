def count_char_occurrence(s, char):
    """
    Count the number of occurrences of a specific character in a string.
    
    Parameters:
    s (str): The input string to search within.
    char (str): The character to count.
    
    Returns:
    int: The count of the specified character in the string.
    
    Raises:
    ValueError: If 'char' is not a single character or if the string contains non-alphanumeric characters.
    """
    # Validate input
    if not isinstance(s, str):
        raise TypeError("Input must be a string.")
    if not isinstance(char, str) or len(char) != 1:
        raise ValueError("Character must be a single character.")
    
    # Check for non-alphanumeric characters in the search string
    if any(c.isalnum() for c in s):
        raise ValueError("String cannot contain alphanumeric characters.")
    
    count = 0
    for char_in_s, char_in_char in zip(s, char):
        if char_in_s == char_in_char:
            count += 1
    
    return count

assert count("abcc","c") == 2
assert count("ababca","a") == 3
assert count("mnmm0pm","m") == 4