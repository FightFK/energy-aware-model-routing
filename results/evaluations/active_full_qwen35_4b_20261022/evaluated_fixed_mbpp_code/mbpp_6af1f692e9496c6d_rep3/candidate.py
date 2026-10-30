def replace_last_element(lst, new_list):
    """
    Replaces the last element of the input list with another list.
    
    Args:
        lst (list): The original list.
        new_list (list): The new list to replace the last element.
        
    Returns:
        list: A new list with the last element replaced.
    """
    if not lst:
        return []
    
    return lst[:-1] + new_list

assert replace_list([1, 3, 5, 7, 9, 10],[2, 4, 6, 8])==[1, 3, 5, 7, 9, 2, 4, 6, 8]
assert replace_list([1,2,3,4,5],[5,6,7,8])==[1,2,3,4,5,6,7,8]
assert replace_list(["red","blue","green"],["yellow"])==["red","blue","yellow"]