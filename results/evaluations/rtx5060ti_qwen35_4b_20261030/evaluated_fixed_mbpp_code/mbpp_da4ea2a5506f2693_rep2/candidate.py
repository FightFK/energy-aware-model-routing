def max_difference_in_pairs(tuple_list):
    """
    Finds the maximum difference between any pair of elements in the given tuple list.
    
    Args:
        tuple_list (list of tuples): A list containing tuples with at least two numeric elements each.
        
    Returns:
        float or int: The maximum absolute difference between any pair of numbers across all tuples.
        
    Raises:
        ValueError: If the input is not a list of tuples or if any tuple has fewer than 2 elements.
    """
    if not isinstance(tuple_list, list):
        raise TypeError("Input must be a list.")
    
    for i, t in enumerate(tuple_list):
        if not isinstance(t, tuple):
            raise TypeError(f"Element at index {i} must be a tuple.")
        if len(t) < 2:
            raise ValueError(f"Tuple at index {i} must have at least 2 elements.")
    
    all_numbers = []
    for t in tuple_list:
        for num in t:
            if not isinstance(num, (int, float)):
                raise TypeError(f"All elements in tuples must be numeric. Found non-numeric value in tuple {t}.")
            all_numbers.append(num)
    
    max_diff = 0.0
    min_val = float('inf')
    max_val = float('-inf')
    
    for num in all_numbers:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num
    
    return max_val - min_val

assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23