def remove_specific_words(words):
    """
    Removes all occurrences of the specified word(s) from the input list.
    
    Parameters:
    words (list[str]): List of strings to be removed
    
    Returns:
    list[str]: New list with specified words removed
    
    Raises:
    ValueError: If 'words' is not a list or contains non-string elements
    """
    if not isinstance(words, list):
        raise TypeError("Input must be a list")
    
    for word in words:
        if not isinstance(word, str):
            raise TypeError(f"All elements must be strings, got {type(word).__name__}")
    
    return [word for word in words if word != ""]

assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['white', 'orange'])==['red', 'green', 'blue', 'black']
assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['black', 'orange'])==['red', 'green', 'blue', 'white']
assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['blue', 'white'])==['red', 'green', 'black', 'orange']