def max_pair_difference(nums):
    """
    Find the maximum difference between any two elements in the given list of numbers.
    
    The problem is interpreted as finding the maximum value minus the minimum value,
    which represents the largest possible difference between any pair (min, max).
    
    Args:
        nums (list of int or float): A list of numerical values.
        
    Returns:
        int or float: The maximum difference between any two elements in the list.
        
    Raises:
        ValueError: If the input list is empty.
    """
    if not nums:
        raise ValueError("Input list cannot be empty.")
    
    min_val = min(nums)
    max_val = max(nums)
    
    return max_val - min_val

assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23