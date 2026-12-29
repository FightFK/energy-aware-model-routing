def find_min_index(tuples):
    """
    Returns the index of the tuple with the minimum value in the list.
    
    Parameters:
        tuples (list of tuples): List of tuples where each element is a number or string.
        
    Returns:
        int: The index of the tuple with the minimum value, or -1 if no such tuple exists.
    """
    min_value = float('inf')
    min_index = -1
    
    for i, (value, _) in enumerate(tuples):
        if value < min_value:
            min_value = value
            min_index = i
            
    return min_index

# Example usage:
if __name__ == "__main__":
    data = [(5, 10), (3, 20), (7, 15)]
    result = find_min_index(data)
    print(f"Minimum value index: {result}")

assert index_minimum([('Rash', 143), ('Manjeet', 200), ('Varsha', 100)]) == 'Varsha'
assert index_minimum([('Yash', 185), ('Dawood', 125), ('Sanya', 175)]) == 'Dawood'
assert index_minimum([('Sai', 345), ('Salman', 145), ('Ayesha', 96)]) == 'Ayesha'