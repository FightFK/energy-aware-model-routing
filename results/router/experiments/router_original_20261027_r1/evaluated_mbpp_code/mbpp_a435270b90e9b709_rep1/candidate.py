def remove_words(words, target_words):
    """
    Remove all occurrences of words in target_words from the given list.

    Parameters:
        words (list): The original list of words.
        target_words (list): The list of words to be removed.

    Returns:
        list: A new list with the specified words removed.
    """
    return [word for word in words if word not in target_words]

assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['white', 'orange'])==['red', 'green', 'blue', 'black']
assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['black', 'orange'])==['red', 'green', 'blue', 'white']
assert remove_words(['red', 'green', 'blue', 'white', 'black', 'orange'],['blue', 'white'])==['red', 'green', 'black', 'orange']