def drop_empty_items(d):
    """
    Drop all keys that have an empty value in the dictionary d.
    
    Parameters:
        d (dict): The input dictionary to process.
    
    Returns:
        dict: A new dictionary with only non-empty keys.
    """
    result = {}
    for key, value in d.items():
        if value is not None and value != {}:
            result[key] = value
    return result

assert drop_empty({'c1': 'Red', 'c2': 'Green', 'c3':None})=={'c1': 'Red', 'c2': 'Green'}
assert drop_empty({'c1': 'Red', 'c2': None, 'c3':None})=={'c1': 'Red'}
assert drop_empty({'c1': None, 'c2': 'Green', 'c3':None})=={ 'c2': 'Green'}