def count_substrings_same_first_last(s: str) -> int:
    """
    Counts the number of substrings where the first and last characters are the same.
    
    A substring from index i to j (inclusive, 0 <= i <= j < len(s)) satisfies the condition if s[i] == s[j].
    For each character at index i, we count how many indices j >= i have s[j] == s[i].
    This is equivalent to: for each unique character, if it appears k times, it contributes k*(k+1)//2 substrings.
    
    Args:
        s (str): Input string
        
    Returns:
        int: Number of substrings with same first and last characters
    """
    from collections import Counter
    
    char_counts = Counter(s)
    total = 0
    
    for count in char_counts.values():
        # If a character appears 'count' times, the number of pairs (i, j) with i <= j 
        # where s[i] == s[j] == that character is count * (count + 1) // 2
        total += count * (count + 1) // 2
        
    return total

assert count_Substring_With_Equal_Ends('aba') == 4
assert count_Substring_With_Equal_Ends('abcab') == 7
assert count_Substring_With_Equal_Ends('abc') == 3