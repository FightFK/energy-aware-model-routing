def prepend_to_list(prefix, item_list):
    """
    Inserts a given string at the beginning of all items in a list.
    
    Args:
        prefix (str): The string to prepend.
        item_list (list): The list of strings to modify.
        
    Returns:
        list: A new list with the prefix added to each item.
    """
    return [prefix + item for item in item_list]

assert add_string([1,2,3,4],'temp{0}')==['temp1', 'temp2', 'temp3', 'temp4']
assert add_string(['a','b','c','d'], 'python{0}')==[ 'pythona', 'pythonb', 'pythonc', 'pythond']
assert add_string([5,6,7,8],'string{0}')==['string5', 'string6', 'string7', 'string8']