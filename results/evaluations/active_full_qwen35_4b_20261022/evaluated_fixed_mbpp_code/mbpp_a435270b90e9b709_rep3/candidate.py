def remove_words(word_list, words_to_remove):
    """
    Removes all occurrences of words in 'words_to_remove' from 'word_list'.
    
    Args:
        word_list (list): The original list of words.
        words_to_remove (list): A list of words to be removed from the main list.
        
    Returns:
        list: A new list with specified words removed.
    """
    return [word for word in word_list if word not in words_to_remove]

assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['white', 'orange'])==['red', 'green', 'blue', 'black']
assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['black', 'orange'])==['red', 'green', 'blue', 'white']
assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['blue', 'white'])==['red', 'green', 'black', 'orange']