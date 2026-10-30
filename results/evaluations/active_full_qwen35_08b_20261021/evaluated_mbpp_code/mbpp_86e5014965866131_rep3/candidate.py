def missing_number(arr):
    """
    Find the missing number in a sorted array of integers.
    
    Parameters:
        arr (list[int]): A sorted list of integers.
        
    Returns:
        int: The missing number, or None if no such number exists.
    """
    n = len(arr)
    # Handle edge case: empty array
    if n == 0:
        return None
    
    # Find the maximum element in the array
    max_val = max(arr)
    
    # Calculate expected missing number based on sorted order
    expected_missing = max_val + 1
    
    # Check if the expected missing number is within bounds
    if expected_missing < 0 or expected_missing > n:
        return None
    
    # Return the expected missing number
    return expected_missing

assert find_missing([1,2,3,5],4) == 4
assert find_missing([1,3,4,5],4) == 2
assert find_missing([1,2,3,5,6,7],5) == 4