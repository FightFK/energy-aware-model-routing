def count_substrings_same_first_last(s: str) -> int:
    """
    Counts the number of substrings where the first and last characters are the same.
    
    A substring is defined by its start and end indices (inclusive).
    For any character at index i, it forms a valid substring with itself (length 1).
    If we have k occurrences of a specific character, the number of substrings 
    starting and ending with that character is k * (k + 1) // 2.
    
    Args:
        s (str): The input string.
        
    Returns:
        int: The total count of such substrings.
    """
    if not s:
        return 0
    
    # Dictionary to store frequency of each character
    char_counts = {}
    
    # Count occurrences of each character
    for char in s:
        char_counts[char] = char_counts.get(char, 0) + 1
    
    total_count = 0
    
    # For each character count k, add k*(k+1)//2 to the total
    for count in char_counts.values():
        total_count += count * (count + 1) // 2
        
    return total_count

# Example usage:
if __name__ == "__main__":
    test_string = "aba"
    result = count_substrings_same_first_last(test_string)
    print(f"Number of substrings with same first and last characters in '{test_string}': {result}")
    # Explanation for "aba":
    # Substrings: "a", "b", "a", "ab", "ba", "aba"
    # Valid ones (first == last): "a", "a", "aba" -> Count = 3

assert count_Substring_With_Equal_Ends('aba') == 4
assert count_Substring_With_Equal_Ends('abcab') == 7
assert count_Substring_With_Equal_Ends('abc') == 3