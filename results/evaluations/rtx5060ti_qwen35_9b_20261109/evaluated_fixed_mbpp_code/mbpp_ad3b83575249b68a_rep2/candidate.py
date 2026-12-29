def drop_empty_items(dictionary):
    """
    Drops empty items (items with None or empty string values) from a dictionary.
    
    Args:
        dictionary (dict): The input dictionary.
        
    Returns:
        dict: A new dictionary with empty items removed.
    """
    return {k: v for k, v in dictionary.items() if v is not None and v != ""}

assert drop_empty({'c1': 'Red', 'c2': 'Green', 'c3':None})=={'c1': 'Red', 'c2': 'Green'}
assert drop_empty({'c1': 'Red', 'c2': None, 'c3':None})=={'c1': 'Red'}
assert drop_empty({'c1': None, 'c2': 'Green', 'c3':None})=={ 'c2': 'Green'}