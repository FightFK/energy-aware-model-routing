def max_element_of_records(records):
    """
    Find the maximum element across all elements in all given tuple records.
    
    Args:
        records (list of tuples): A list containing multiple tuples.
        
    Returns:
        The maximum value found among all elements in all tuples.
        
    Raises:
        ValueError: If the input list is empty or contains no comparable elements.
    """
    if not records:
        raise ValueError("Input list of records cannot be empty.")
    
    max_val = None
    
    for record in records:
        if not isinstance(record, tuple):
            raise TypeError(f"Each record must be a tuple, got {type(record).__name__}.")
        
        for element in record:
            if max_val is None:
                max_val = element
            else:
                try:
                    if element > max_val:
                        max_val = element
                except TypeError:
                    raise TypeError(f"Cannot compare elements of different types: {type(element).__name__} and {type(max_val).__name__}.")
    
    return max_val

assert find_max([(2, 4), (6, 7), (5, 1), (6, 10), (8, 7)]) == 10
assert find_max([(3, 5), (7, 8), (6, 2), (7, 11), (9, 8)]) == 11
assert find_max([(4, 6), (8, 9), (7, 3), (8, 12), (10, 9)]) == 12