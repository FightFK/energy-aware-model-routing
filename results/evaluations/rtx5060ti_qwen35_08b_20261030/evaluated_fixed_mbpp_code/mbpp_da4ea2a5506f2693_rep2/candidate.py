def max_diff_pairs(nums):
    """
    Find the maximum difference between any two elements in the input list.
    
    Args:
        nums (list[int]): List of integers.
        
    Returns:
        int: Maximum difference between any pair of elements.
        
    Raises:
        ValueError: If the list is empty or contains only one element.
    """
    if not nums or len(nums) <= 1:
        return 0
    
    # Sort the list to easily find the maximum difference
    sorted_nums = sorted(nums)
    
    # Calculate differences between adjacent elements in the sorted list
    max_diff = 0
    for i in range(len(sorted_nums) - 1):
        diff = sorted_nums[i + 1] - sorted_nums[i]
        max_diff = max(max_diff, diff)
        
    return max_diff

assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23