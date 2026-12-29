def max_increasing_subseq_sum(arr, k):
    """
    Finds the maximum sum of an increasing subsequence that:
    1. Starts at or before index i (for all i < k)
    2. Includes the element at index k
    3. Is strictly increasing
    
    Args:
        arr (List[int]): Input list of integers
        k (int): Index of the required element to include (0-based)
    
    Returns:
        int: Maximum sum satisfying the conditions, or -1 if no such subsequence exists
    """
    n = len(arr)
    if k < 0 or k >= n:
        return -1
    
    # dp[i] will store the maximum increasing subsequence sum ending at index i
    dp = [arr[0]] * n
    
    # Build DP table for all indices up to k
    for i in range(1, k + 1):
        current_max = arr[i]
        for j in range(i):
            if arr[j] < arr[i]:
                current_max = max(current_max, dp[j] + arr[i])
        dp[i] = current_max
    
    # If the element at k itself cannot form a valid increasing subsequence 
    # (e.g., it's smaller than all previous elements and we can't extend anything),
    # check if there's any valid path ending at k.
    # Our DP already handles this by taking arr[i] as base case.
    
    return dp[k]

# Example usage:
# arr = [1, 3, 2, 5, 4]
# k = 3 (element 5)
# Valid increasing subsequences including index 3:
# [1, 3, 5] -> sum 9
# [1, 2, 5] -> sum 8
# [3, 5] -> sum 8
# [2, 5] -> sum 7
# [5] -> sum 5
# Maximum is 9

assert max_sum_increasing_subseq([1, 101, 2, 3, 100, 4, 5 ], 7, 4, 6) == 11
assert max_sum_increasing_subseq([1, 101, 2, 3, 100, 4, 5 ], 7, 2, 5) == 7
assert max_sum_increasing_subseq([11, 15, 19, 21, 26, 28, 31], 7, 2, 4) == 71