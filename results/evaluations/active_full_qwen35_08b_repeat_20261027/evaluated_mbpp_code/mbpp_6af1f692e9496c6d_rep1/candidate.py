def replace_last_element(lst, new_list):
    """
    Replace the last element of the input list with the provided new list.
    
    Parameters:
    lst (list): The original list to modify.
    new_list (list): The list to replace the last element with.
    
    Returns:
    list: A new list containing the modified elements.
    """
    # Create a copy of the input list to avoid modifying the original
    result = lst.copy()
    
    # Replace the last element with the new list
    if len(result) > 0:
        result.pop()
        result.append(new_list)
    
    return result

assert replace_list([1, 3, 5, 7, 9, 10],[2, 4, 6, 8])==[1, 3, 5, 7, 9, 2, 4, 6, 8]
assert replace_list([1,2,3,4,5],[5,6,7,8])==[1,2,3,4,5,6,7,8]
assert replace_list(["red","blue","green"],["yellow"])==["red","blue","yellow"]