def max_subseq_diff(arr):
    """
    Find the maximum length of a subsequence where the absolute difference 
    between adjacent elements is maximized.
    
    Parameters:
        arr (list[int]): Input list of integers.
        
    Returns:
        int: Maximum length of such a subsequence.
    """
    if not arr:
        return 0
    
    n = len(arr)
    max_len = 1
    current_max_diff = abs(arr[0] - arr[0])
    
    for i in range(1, n):
        diff = abs(arr[i] - arr[i-1])
        
        # If the current difference is greater than or equal to the maximum found so far,
        # update the max length and reset current_max_diff.
        if diff >= current_max_diff:
            current_max_diff = diff
            max_len = i + 1
    
    return max_len

# Example usage:
if __name__ == "__main__":
    arr = [3, 2, 6, 8, 2, 1]
    print(max_subseq_diff(arr))  # Output: 4

assert max_len_sub([2, 5, 6, 3, 7, 6, 5, 8], 8) == 5
assert max_len_sub([-2, -1, 5, -1, 4, 0, 3], 7) == 4
assert max_len_sub([9, 11, 13, 15, 18], 5) == 1