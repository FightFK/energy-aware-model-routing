def max_length_subsequence_diff(arr, diff):
    """
    Find the maximum length of a subsequence where the difference between 
    adjacent elements is exactly `diff`.
    
    Args:
        arr (List[int]): Input list of integers.
        diff (int): Required difference between adjacent elements in the subsequence.
        
    Returns:
        int: Maximum length of such a subsequence.
    """
    if not arr:
        return 0

    # Dictionary to store the max length ending at each number
    dp = {}
    max_len = 1

    for num in arr:
        prev = num - diff
        current_len = dp.get(prev, 0) + 1
        dp[num] = current_len
        if current_len > max_len:
            max_len = current_len

    return max_len

assert max_len_sub([2, 5, 6, 3, 7, 6, 5, 8], 8) == 5
assert max_len_sub([-2, -1, 5, -1, 4, 0, 3], 7) == 4
assert max_len_sub([9, 11, 13, 15, 18], 5) == 1