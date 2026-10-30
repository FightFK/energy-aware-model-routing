def are_all_different(nums):
    """
    Determine if all numbers in the list are different from each other.
    
    Parameters:
        nums (list of int/float): List of numeric values.
        
    Returns:
        bool: True if all numbers are unique, False otherwise.
    """
    return len(set(nums)) == len(nums)

assert test_distinct([1,5,7,9]) == True
assert test_distinct([2,4,5,5,7,9]) == False
assert test_distinct([1,2,3]) == True