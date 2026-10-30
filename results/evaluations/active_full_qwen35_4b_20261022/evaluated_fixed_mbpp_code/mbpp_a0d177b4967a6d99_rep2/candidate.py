import re

def match_pattern(s):
    """
    Returns True if the string contains 'a' followed by 2 or 3 'b's.
    Returns False otherwise.
    """
    pattern = r'a[b]{2,3}'
    return bool(re.search(pattern, s))

assert text_match_two_three("ac")==('Not matched!')
assert text_match_two_three("dc")==('Not matched!')
assert text_match_two_three("abbbba")==('Found a match!')