def check_sequence(patterns, text):
    """
    Checks if the given text follows the sequence of patterns.
    
    Args:
        patterns (list of str): List of pattern strings to match in order.
        text (str): The input text to validate against the patterns.
        
    Returns:
        bool: True if the text matches all patterns in sequence, False otherwise.
    """
    words = text.split()
    
    for i, pattern in enumerate(patterns):
        if i >= len(words):
            return False
        if words[i] != pattern:
            return False
            
    return True

assert is_samepatterns(["red","green","green"], ["a", "b", "b"])==True 
assert is_samepatterns(["red","green","greenn"], ["a","b","b"])==False 
assert is_samepatterns(["red","green","greenn"], ["a","b"])==False 