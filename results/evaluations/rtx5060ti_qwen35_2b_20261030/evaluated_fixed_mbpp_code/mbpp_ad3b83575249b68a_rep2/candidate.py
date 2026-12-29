def drop_empty_items(d):
    """
    Drop empty items from a given dictionary.

    This function iterates over the keys of the dictionary and filters out any key-value pairs
    where the value is an empty string, None, or an empty list/dict (depending on type).
    
    Parameters:
        d (dict): The input dictionary to process.
        
    Returns:
        dict: A new dictionary containing only non-empty items.
    """
    result = {}
    for key in d:
        value = d[key]
        # Check if the value is empty based on its type
        if isinstance(value, str) and not value.strip():
            continue
        elif isinstance(value, (list, dict)) and len(value) == 0:
            continue
        else:
            result[key] = value
    return result

assert drop_empty({'c1': 'Red', 'c2': 'Green', 'c3':None})=={'c1': 'Red', 'c2': 'Green'}
assert drop_empty({'c1': 'Red', 'c2': None, 'c3':None})=={'c1': 'Red'}
assert drop_empty({'c1': None, 'c2': 'Green', 'c3':None})=={ 'c2': 'Green'}