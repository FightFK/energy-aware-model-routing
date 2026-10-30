def match_abbb(s):
    """
    Matches a string where there is exactly one 'a' followed by exactly two or three 'b's.
    
    Parameters:
        s (str): The input string to check.
        
    Returns:
        bool: True if the pattern matches, False otherwise.
    """
    # Check for at least one 'a'
    if not s or not s.count('a'):
        return False
    
    # Count occurrences of 'a' and 'b'
    a_count = s.count('a')
    b_count = s.count('b')
    
    # Ensure there is exactly one 'a' followed by at least two 'b's
    if a_count == 0:
        return False
    
    # Check that the second character is 'b' and count consecutive 'b's
    if not s[1] == 'b':
        return False
    
    b_consecutive = 0
    for i in range(2, len(s)):
        if s[i] == 'b':
            b_consecutive += 1
        else:
            # If we hit an 'a' or end of string before enough 'b's, break
            if a_count > 0 and s[i] == 'a':
                return False
            if b_consecutive >= 2:
                return True
            b_consecutive = 0
    
    # If we reach the end without finding enough 'b's after one 'a'
    if b_consecutive < 2:
        return False
    
    return True

assert text_match_two_three("ac")==('Not matched!')
assert text_match_two_three("dc")==('Not matched!')
assert text_match_two_three("abbbba")==('Found a match!')