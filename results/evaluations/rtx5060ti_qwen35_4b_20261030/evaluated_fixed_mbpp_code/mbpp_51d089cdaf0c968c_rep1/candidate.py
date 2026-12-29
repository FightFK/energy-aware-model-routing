def has_subset_with_sum(nums, target):
    """
    Determines if there exists a subset of nums that sums up to target.
    
    Args:
        nums (list[int]): List of integers.
        target (int): Target sum to achieve.
        
    Returns:
        bool: True if such a subset exists, False otherwise.
    """
    dp = [False] * (target + 1)
    dp[0] = True
    
    for num in nums:
        if num > target:
            continue
        for s in range(target, num - 1, -1):
            if dp[s - num]:
                dp[s] = True
                
    return dp[target]

assert is_subset_sum([3, 34, 4, 12, 5, 2], 6, 9) == True
assert is_subset_sum([3, 34, 4, 12, 5, 2], 6, 30) == False
assert is_subset_sum([3, 34, 4, 12, 5, 2], 6, 15) == True