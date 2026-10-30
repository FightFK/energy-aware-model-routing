def find_max_indices(nums):
    """
    Find all index positions of the maximum value(s) in a list.
    
    Parameters:
    nums (list): Input list of numbers
    
    Returns:
    list: List of indices where the maximum value occurs
    
    Example:
    >>> find_max_indices([3, 1, 4, 1, 5, 9, 2])
    [5]
    
    >>> find_max_indices([1, 2, 2, 3, 3, 4])
    [3, 4]
    """
    if not nums:
        return []
    
    max_val = max(nums)
    indices = [i for i, x in enumerate(nums) if x == max_val]
    return indices

assert position_max([12,33,23,10,67,89,45,667,23,12,11,10,54])==[7]
assert position_max([1,2,2,2,4,4,4,5,5,5,5])==[7,8,9,10]
assert position_max([2,1,5,6,8,3,4,9,10,11,8,12])==[11]