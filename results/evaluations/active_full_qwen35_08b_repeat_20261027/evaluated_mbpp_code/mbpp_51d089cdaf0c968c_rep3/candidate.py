def has_subset_with_sum(subset, target):
    """
    Check if any subset of 'subset' sums exactly to 'target'.
    
    Parameters:
        subset (set): The input set of integers.
        target (int): The desired sum.
    
    Returns:
        bool: True if a subset exists with the given sum, False otherwise.
    """
    n = len(subset)
    for i in range(n):
        current_sum = 0
        for j in range(i + 1, n):
            current_sum += subset[j]
            if current_sum == target:
                return True
    return False

assert is_subset_sum([3, 34, 4, 12, 5, 2], 6, 9) == True
assert is_subset_sum([3, 34, 4, 12, 5, 2], 6, 30) == False
assert is_subset_sum([3, 34, 4, 12, 5, 2], 6, 15) == True