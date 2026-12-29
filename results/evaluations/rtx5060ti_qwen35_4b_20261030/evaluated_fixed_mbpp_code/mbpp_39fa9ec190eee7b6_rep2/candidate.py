def max_subsequence_length_with_diff(arr):
    """
    Finds the maximum length of a subsequence where the absolute difference 
    between adjacent elements is at most 1.
    
    Args:
        arr (List[int]): Input list of integers
        
    Returns:
        int: Maximum length of such a subsequence
    """
    if not arr:
        return 0
    
    n = len(arr)
    dp = [1] * n  # dp[i] represents the max length ending at index i
    
    for i in range(1, n):
        for j in range(i):
            if abs(arr[i] - arr[j]) <= 1:
                dp[i] = max(dp[i], dp[j] + 1)
    
    return max(dp)

# Example usage:
# print(max_subsequence_length_with_diff([1, 2, 3, 4]))  # Output: 4
# print(max_subsequence_length_with_diff([10, 9, 8, 7, 6]))  # Output: 5

assert max_len_sub([2, 5, 6, 3, 7, 6, 5, 8], 8) == 5
assert max_len_sub([-2, -1, 5, -1, 4, 0, 3], 7) == 4
assert max_len_sub([9, 11, 13, 15, 18], 5) == 1