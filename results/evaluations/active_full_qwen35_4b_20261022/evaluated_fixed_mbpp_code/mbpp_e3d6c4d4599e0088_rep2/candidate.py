def extract_index_min_value_record(tuples_list):
    """
    Extracts the record (tuple) that has the minimum value among all elements in the list of tuples.
    
    If multiple tuples have the same minimum value, returns the first occurrence.
    
    Parameters:
        tuples_list (list of tuples): List containing tuples of comparable elements.
        
    Returns:
        tuple: The tuple with the minimum value.
        
    Raises:
        ValueError: If the input list is empty.
    """
    if not tuples_list:
        raise ValueError("Input list cannot be empty.")
    
    min_value = float('inf')
    min_record = None
    
    for record in tuples_list:
        # Assuming each tuple contains a single value or we want to compare based on the first element
        # If you need to handle multi-element tuples differently, adjust this line.
        current_value = record[0] if isinstance(record, tuple) and len(record) > 0 else None
        
        if current_value is not None:
            if current_value < min_value:
                min_value = current_value
                min_record = record
                
    return min_record

assert index_minimum([('Rash', 143), ('Manjeet', 200), ('Varsha', 100)]) == 'Varsha'
assert index_minimum([('Yash', 185), ('Dawood', 125), ('Sanya', 175)]) == 'Dawood'
assert index_minimum([('Sai', 345), ('Salman', 145), ('Ayesha', 96)]) == 'Ayesha'