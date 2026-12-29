def drop_empty_items(dictionary):
    """
    Returns a new dictionary with all empty items removed.
    An item is considered empty if its value is None, False, 0, "", [], {}, or set().
    """
    return {k: v for k, v in dictionary.items() if not (v is None or v == False or v == 0 or v == "" or v == [] or v == {} or v == set())}

assert drop_empty({'c1': 'Red', 'c2': 'Green', 'c3':None})=={'c1': 'Red', 'c2': 'Green'}
assert drop_empty({'c1': 'Red', 'c2': None, 'c3':None})=={'c1': 'Red'}
assert drop_empty({'c1': None, 'c2': 'Green', 'c3':None})=={ 'c2': 'Green'}