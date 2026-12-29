def are_all_different(numbers):
    """
    Determines whether all numbers in the list are unique (different from each other).
    
    Args:
        numbers (list): A list of numbers (int or float).
        
    Returns:
        bool: True if all numbers are different, False otherwise.
    """
    return len(numbers) == len(set(numbers))

assert test_distinct([1,5,7,9]) == True
assert test_distinct([2,4,5,5,7,9]) == False
assert test_distinct([1,2,3]) == True