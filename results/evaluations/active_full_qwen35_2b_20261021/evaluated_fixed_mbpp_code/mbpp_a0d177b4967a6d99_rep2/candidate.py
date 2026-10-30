import re

def match_abbb():
    """
    Matches a string that has an 'a' followed by two or three 'b's.
    
    Returns:
        bool: True if the pattern is found, False otherwise.
    """
    return bool(re.search(r'a{1,3}b', input_string))

def match_abbb(input_string):
    """
    Matches a string that has an 'a' followed by two or three 'b's.
    
    Args:
        input_string (str): The string to check.
        
    Returns:
        bool: True if the pattern is found, False otherwise.
    """
    return bool(re.search(r'a{1,3}b', input_string))

# Example usage:
if __name__ == "__main__":
    test_cases = [
        "abbb",
        "aabb",
        "aab",
        "aaabbb",
        "abc",
        "a"
    ]
    
    for case in test_cases:
        print(f"'{case}': {match_abbb(case)}")

assert text_match_two_three("ac")==('Not matched!')
assert text_match_two_three("dc")==('Not matched!')
assert text_match_two_three("abbbba")==('Found a match!')