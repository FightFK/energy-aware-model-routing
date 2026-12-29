def find_smallest_number(numbers):
    """
    Find the smallest number in a list of integers.
    
    Parameters:
    numbers (list[int]): A list of integers
    
    Returns:
    int: The smallest number in the list
    
    Raises:
    ValueError: If the list is empty
    """
    if not numbers:
        raise ValueError("List cannot be empty")
    
    return min(numbers)

assert smallest_num([10, 20, 1, 45, 99]) == 1
assert smallest_num([1, 2, 3]) == 1
assert smallest_num([45, 46, 50, 60]) == 45