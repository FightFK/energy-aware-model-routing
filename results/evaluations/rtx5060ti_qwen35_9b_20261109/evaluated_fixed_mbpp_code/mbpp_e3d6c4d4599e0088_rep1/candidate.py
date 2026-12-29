def get_index_min_record(tuples_list):
    """
    Extracts the tuple with the minimum value at the specified index.
    
    Args:
        tuples_list (list of tuple): List of tuples to search through.
        index (int): The index position to compare values at.
        
    Returns:
        tuple: The tuple with the smallest value at the given index, or None if list is empty.
        
    Raises:
        IndexError: If the provided index is out of range for any tuple in the list.
        TypeError: If input is not a list of tuples.
    """
    if not isinstance(tuples_list, list):
        raise TypeError("Input must be a list.")
    
    if len(tuples_list) == 0:
        return None
    
    # Validate that all elements are tuples and check index validity
    for i, t in enumerate(tuples_list):
        if not isinstance(t, tuple):
            raise TypeError(f"All elements must be tuples. Found {type(t)} at index {i}.")
        if index < 0 or index >= len(t):
            raise IndexError(f"Index {index} is out of range for tuple at list index {i}.")
    
    # Find the tuple with the minimum value at the specified index
    min_tuple = min(tuples_list, key=lambda t: t[index])
    return min_tuple

# Example usage:
if __name__ == "__main__":
    data = [(1, 'a'), (3, 'b'), (2, 'c')]
    result = get_index_min_record(data, 0)
    print(result)  # Output: (1, 'a')

assert index_minimum([('Rash', 143), ('Manjeet', 200), ('Varsha', 100)]) == 'Varsha'
assert index_minimum([('Yash', 185), ('Dawood', 125), ('Sanya', 175)]) == 'Dawood'
assert index_minimum([('Sai', 345), ('Salman', 145), ('Ayesha', 96)]) == 'Ayesha'