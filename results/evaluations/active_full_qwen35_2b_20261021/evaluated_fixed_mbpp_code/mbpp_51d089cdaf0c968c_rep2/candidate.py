def has_subset_sum(nums, target):
    """
    Determine if there exists a subset of nums that sums up to target.
    
    Args:
        nums (list[int]): List of non-negative integers.
        target (int): Target sum to achieve.
    
    Returns:
        bool: True if a subset with the given sum exists, False otherwise.
    """
    n = len(nums)
    dp = [False] * (target + 1)
    dp[0] = True

    for num in nums:
        for s in range(target, num - 1, -1):
            if dp[s - num]:
                dp[s] = True
                break

    return dp[target]

assert is_subset_sum([3, 34, 4, 12, 5, 2], 6, 9) == True
assert is_subset_sum([3, 34, 4, 12, 5, 2], 6, 30) == False
assert is_subset_sum([3, 34, 4, 12, 5, 2], 6, 15) == True