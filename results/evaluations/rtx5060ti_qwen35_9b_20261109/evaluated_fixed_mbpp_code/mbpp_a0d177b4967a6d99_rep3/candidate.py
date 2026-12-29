import re

def match_ab_pattern(s):
    """
    Matches a string that has an 'a' followed by two to three 'b's.
    
    Args:
        s (str): The input string to search.
        
    Returns:
        bool: True if the pattern is found, False otherwise.
    """
    pattern = r'a\b{2,3}'
    return bool(re.search(pattern, s))

assert text_match_two_three("ac")==('Not matched!')
assert text_match_two_three("dc")==('Not matched!')
assert text_match_two_three("abbbba")==('Found a match!')