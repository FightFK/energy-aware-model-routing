def extract_rear_indices(string_tuple):
    """
    Extracts the rear (last) character/index element from each string in the given tuple.
    
    Args:
        string_tuple (tuple): A tuple of strings.
        
    Returns:
        list: A list containing the last character of each string in the input tuple.
    """
    return [s[-1] for s in string_tuple if len(s) > 0]

assert extract_rear(('Mers', 'for', 'Vers') ) == ['s', 'r', 's']
assert extract_rear(('Avenge', 'for', 'People') ) == ['e', 'r', 'e']
assert extract_rear(('Gotta', 'get', 'go') ) == ['a', 't', 'o']