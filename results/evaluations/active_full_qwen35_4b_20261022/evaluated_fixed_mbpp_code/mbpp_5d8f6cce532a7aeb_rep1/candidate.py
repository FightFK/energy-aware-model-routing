```python
def count_substrings_same_first_last(s: str) -> int:
    """
    Counts the number of substrings where the first and last characters are the same.
    
    A substring from index i to j (inclusive, 0 <= i <= j < len(s)) satisfies the condition if s[i] == s[j].
    
    Approach:
    For each character at index i, we count how many times it appears in the string after or at i.
    If a character 'c' appears k times total in the string, then for each occurrence of 'c', 
    there are (number of occurrences of 'c' from that point onwards) substrings starting and ending with 'c'.
    
    More simply: For each unique character c, if it appears n_c times at indices p_1, p_2, ..., p_n_c,
    the number of valid substrings using only this character is C(n_c + 1, 2) = (n_c * (n_c + 1)) // 2.
    This is because any pair of indices (i, j) with i <= j and s[i] == s[j] forms a valid substring.
    
    Example: "aba" -> 'a' appears at 0, 2 (count=2), 'b' appears at 1 (count=1).
    Substrings: "a"(0-0), "b"(1-1), "a"(2-2), "ab"(no), "ba"(no), "aba"(0-2). Total = 4.
    Formula check: a->2*(3)//2=3, b->1*2//2=1 -> total 4. Correct.
    
    Time Complexity: O(n) where n is the length of string s.
    Space Complexity: O(1) since we only store counts for characters (at most 26 or 52 depending on encoding).
    """
    from collections import Counter
    
    char_counts = Counter(s)
    
    total_count = 0
    for count in char_counts.values():
        # Number of ways to choose two indices (i, j) with i <= j from 'count' occurrences
        # This is equivalent to choosing 2 items with replacement where order doesn't matter and we include the same index twice.
        # Formula: n * (n +

assert count_Substring_With_Equal_Ends('aba') == 4
assert count_Substring_With_Equal_Ends('abcab') == 7
assert count_Substring_With_Equal_Ends('abc') == 3