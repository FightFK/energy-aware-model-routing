def find_min_index(tuples):
    """
    Extracts the index of the minimum value tuple from a list of tuples.
    
    Parameters:
    tuples (list): List of tuples where each tuple contains comparable elements
    
    Returns:
    int or None: Index of the first occurrence of the minimum value tuple, 
                  or None if the input is empty
    
    Example:
    >>> find_min_index([(1, 2), (3, 4), (5, 6)])
    0
    >>> find_min_index([(10, 20), (1, 1), (3, 3)])
    1
    """
    if not tuples:
        return None
    
    min_value = tuples[0]
    min_index = 0
    
    for i in range(1, len(tuples)):
        if tuples[i] < min_value:
            min_value = tuples[i]
            min_index = i
            
    return min_index

assert index_minimum([('Rash', 143), ('Manjeet', 200), ('Varsha', 100)]) == 'Varsha'
assert index_minimum([('Yash', 185), ('Dawood', 125), ('Sanya', 175)]) == 'Dawood'
assert index_minimum([('Sai', 345), ('Salman', 145), ('Ayesha', 96)]) == 'Ayesha'