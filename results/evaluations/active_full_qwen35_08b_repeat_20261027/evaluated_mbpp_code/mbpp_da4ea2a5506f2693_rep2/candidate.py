def max_diff_pairs(nums):
    """
    Find the maximum difference between any two elements in the input list.
    
    Args:
        nums (list[int]): List of integers.
        
    Returns:
        int: Maximum absolute difference between any pair of elements.
    """
    if not nums:
        return 0
    
    # Sort the list to easily find adjacent differences
    sorted_nums = sorted(nums)
    
    max_diff = 0
    for i in range(len(sorted_nums)):
        diff = sorted_nums[i] - sorted_nums[i-1]
        max_diff = max(max_diff, diff)
        
        # Also check the reverse difference (last element minus first)
        if len(sorted_nums) > 1:
            diff = sorted_nums[-1] - sorted_nums[0]
            max_diff = max(max_diff, diff)
    
    return max_diff

assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23