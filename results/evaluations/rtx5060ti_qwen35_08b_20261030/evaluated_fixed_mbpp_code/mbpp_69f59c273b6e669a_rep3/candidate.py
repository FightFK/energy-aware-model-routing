def max_word_length(word_list):
    """
    Find the length of the longest word in a list of words.
    
    Parameters:
    word_list (list[str]): List of strings representing words
    
    Returns:
    int: The length of the longest word, or 0 if no words are provided
    
    Raises:
    ValueError: If the input is not a list of strings
    """
    if not isinstance(word_list, list):
        raise TypeError("Input must be a list")
    
    for word in word_list:
        if not isinstance(word, str):
            raise TypeError(f"Each element must be a string")
        
        if len(word) == 0:
            return 0
    
    max_length = 0
    for word in word_list:
        length = len(word)
        if length > max_length:
            max_length = length
            
    return max_length

assert len_log(["python","PHP","bigdata"]) == 7
assert len_log(["a","ab","abc"]) == 3
assert len_log(["small","big","tall"]) == 5