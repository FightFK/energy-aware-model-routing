def count_substrings_with_same_first_last(s: str) -> int:
    """
    Count the number of substrings in string s that have the same first and last character.
    
    A substring is defined as a contiguous sequence of characters within the string.
    For example, in "abba", the substrings are: 'a', 'b', 'b', 'a', 'ab', 'bb', 'ba', 'abb', 'bba', 'abba'.
    Substrings with same first and last character include: 'a' (first='a', last='a'), 
    'b' (first='b', last='b'), 'bb' (first='b', last='b'), 'ba' (first='b', last='a' - no), etc.
    
    Args:
        s (str): Input string containing uppercase and/or lowercase letters.
        
    Returns:
        int: Number of substrings where the first character equals the last character.
    """
    if not s:
        return 0
    
    count = 0
    n = len(s)
    
    # For each starting position, check all ending positions
    for i in range(n):
        first_char = s[i]
        
        # Check all possible end positions from i+1 to n-1
        for j in range(i + 1, n):
            last_char = s[j]
            
            if first_char == last_char:
                count += 1
                
    return count

assert count_Substring_With_Equal_Ends('aba') == 4
assert count_Substring_With_Equal_Ends('abcab') == 7
assert count_Substring_With_Equal_Ends('abc') == 3