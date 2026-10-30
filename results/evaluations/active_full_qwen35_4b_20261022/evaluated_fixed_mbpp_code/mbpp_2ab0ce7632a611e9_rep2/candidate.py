def max_element_of_tuples(tuple_records):
    """
    Finds the maximum element among all elements in the given list of tuples.
    
    Args:
        tuple_records (list of tuple): A list containing tuples with comparable elements.
        
    Returns:
        The maximum value found across all tuples.
        
    Raises:
        ValueError: If the input list is empty.
    """
    if not tuple_records:
        raise ValueError("Input list cannot be empty.")
    
    max_value = float('-inf')
    
    for record in tuple_records:
        for element in record:
            if element > max_value:
                max_value = element
                
    return max_value

assert find_max([(2, 4), (6, 7), (5, 1), (6, 10), (8, 7)]) == 10
assert find_max([(3, 5), (7, 8), (6, 2), (7, 11), (9, 8)]) == 11
assert find_max([(4, 6), (8, 9), (7, 3), (8, 12), (10, 9)]) == 12