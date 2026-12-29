def word_pattern(pattern: str, s: str) -> bool:
    """
    Check if string s follows the pattern given by pattern.
    
    A phrase follows a pattern if there is a bijection between each character 
    in the pattern and each word in the string.
    
    Args:
        pattern (str): The pattern string containing only lowercase English letters.
        s (str): The input string to check against the pattern, with words separated by spaces.
        
    Returns:
        bool: True if s follows the pattern, False otherwise.
    """
    words = s.split()
    
    # If lengths don't match, it can't follow the pattern
    if len(pattern) != len(words):
        return False
    
    char_to_word = {}
    word_to_char = {}
    
    for char, word in zip(pattern, words):
        # Check if character already maps to a different word
        if char in char_to_word:
            if char_to_word[char] != word:
                return False
        else:
            char_to_word[char] = word
        
        # Check if word already maps to a different character
        if word in word_to_char:
            if word_to_char[word] != char:
                return False
        else:
            word_to_char[word] = char
            
    return True

assert is_samepatterns(["red","green","green"], ["a", "b", "b"])==True 
assert is_samepatterns(["red","green","greenn"], ["a","b","b"])==False 
assert is_samepatterns(["red","green","greenn"], ["a","b"])==False 