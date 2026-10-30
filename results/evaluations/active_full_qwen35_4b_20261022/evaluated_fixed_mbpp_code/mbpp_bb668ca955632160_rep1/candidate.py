def remove_elements_from_list(main_list, elements_to_remove):
    """
    Removes all elements from main_list that are present in elements_to_remove.
    
    Args:
        main_list (list): The list from which elements will be removed.
        elements_to_remove (list): The list of elements to remove from main_list.
        
    Returns:
        list: A new list with the specified elements removed.
    """
    return [item for item in main_list if item not in elements_to_remove]

assert remove_elements([1,2,3,4,5,6,7,8,9,10],[2,4,6,8])==[1, 3, 5, 7, 9, 10]
assert remove_elements([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],[1, 3, 5, 7])==[2, 4, 6, 8, 9, 10]
assert remove_elements([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],[5,7])==[1, 2, 3, 4, 6, 8, 9, 10]