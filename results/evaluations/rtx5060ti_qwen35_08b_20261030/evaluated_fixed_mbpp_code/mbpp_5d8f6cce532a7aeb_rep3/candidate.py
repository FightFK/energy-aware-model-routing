def count_substrings_same_first_last(s):
    """
    Count the number of substrings where the first character equals the last character.
    
    Parameters:
        s (str): Input string
    
    Returns:
        int: Number of such substrings
    """
    if not s:
        return 0

    count = 0
    n = len(s)

    # Iterate through each position as the last character
    for i in range(n):
        last_char = s[i]
        
        # Check all positions j < i where s[j] == last_char
        for j in range(i - 1, -1, -1):
            if s[j] == last_char:
                count += 1

    return count


# Example usage:
if __name__ == "__main__":
    test_strings = ["abc", "abacaba", "aaaaa", "abcdefg"]
    for s in test_strings:
        print(f"String '{s}': {count_substrings_same_first_last(s)}")

assert count_Substring_With_Equal_Ends('aba') == 4
assert count_Substring_With_Equal_Ends('abcab') == 7
assert count_Substring_With_Equal_Ends('abc') == 3