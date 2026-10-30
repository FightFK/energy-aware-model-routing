def max_length_list(lst):
    """
    Find the list with the maximum length in a given list of lists.
    
    Parameters:
        lst (list of list): A list containing multiple sublists.
        
    Returns:
        list: The sublist with the maximum length.
    """
    if not lst:
        return []
    
    max_length = 0
    max_list = None
    
    for sublist in lst:
        current_length = len(sublist)
        if current_length > max_length:
            max_length = current_length
            max_list = sublist
    
    return max_list

assert max_length([[0], [1, 3], [5, 7], [9, 11], [13, 15, 17]])==(3, [13, 15, 17])
assert max_length([[1], [5, 7], [10, 12, 14,15]])==(4, [10, 12, 14,15])
assert max_length([[5], [15,20,25]])==(3, [15,20,25])