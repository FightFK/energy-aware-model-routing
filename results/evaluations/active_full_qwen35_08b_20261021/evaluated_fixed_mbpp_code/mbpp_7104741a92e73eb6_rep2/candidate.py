def count_char_frequency(s: str) -> dict:
    """
    Count the frequency of each character in a given string.
    
    Parameters:
        s (str): The input string to analyze.
        
    Returns:
        dict: A dictionary mapping each character to its frequency.
              Keys are characters, values are their counts.
    """
    from collections import Counter
    
    return Counter(s).most_common(1)[0][1] if s else {}

assert char_frequency('python')=={'p': 1, 'y': 1, 't': 1, 'h': 1, 'o': 1, 'n': 1}
assert char_frequency('program')=={'p': 1, 'r': 2, 'o': 1, 'g': 1, 'a': 1, 'm': 1}
assert char_frequency('language')=={'l': 1, 'a': 2, 'n': 1, 'g': 2, 'u': 1, 'e': 1}