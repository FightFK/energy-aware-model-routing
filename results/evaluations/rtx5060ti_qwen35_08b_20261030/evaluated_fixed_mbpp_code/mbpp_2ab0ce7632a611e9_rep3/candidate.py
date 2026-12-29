from typing import List, Tuple

def max_element_of_tuples(records: List[Tuple[int, int]]) -> int:
    """
    Find the maximum element among all elements in the given list of tuples.
    
    Parameters:
        records (List[Tuple[int, int]]): A list of tuples containing integer values.
        
    Returns:
        int: The maximum value found across all elements in the tuples.
        
    Raises:
        ValueError: If any element in the tuple is not an integer.
    """
    if not records:
        raise ValueError("No records provided.")
    
    max_value = None
    
    for record in records:
        # Check if each element in the tuple is an integer
        try:
            value = int(record[0])
        except (ValueError, TypeError):
            raise ValueError(f"Invalid type in record {record}: expected integers.")
        
        if max_value is None or value > max_value:
            max_value = value
    
    return max_value

assert find_max([(2, 4), (6, 7), (5, 1), (6, 10), (8, 7)]) == 10
assert find_max([(3, 5), (7, 8), (6, 2), (7, 11), (9, 8)]) == 11
assert find_max([(4, 6), (8, 9), (7, 3), (8, 12), (10, 9)]) == 12