def remove_words(words_list, words_to_remove):
    """
    Removes specific words from a given list.
    
    Parameters:
    words_list (list of str): The original list of words.
    words_to_remove (list of str or set of str): Words to be removed.
    
    Returns:
    list of str: A new list with the specified words removed.
    """
    if not isinstance(words_to_remove, set):
        words_to_remove = set(words_to_remove)
    
    return [word for word in words_list if word not in words_to_remove]

assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['white', 'orange'])==['red', 'green', 'blue', 'black']
assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['black', 'orange'])==['red', 'green', 'blue', 'white']
assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['blue', 'white'])==['red', 'green', 'black', 'orange']