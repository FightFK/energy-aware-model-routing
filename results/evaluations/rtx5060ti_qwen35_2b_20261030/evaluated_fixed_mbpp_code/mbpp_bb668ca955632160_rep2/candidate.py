def remove_elements_from_list(lst1, lst2):
    """
    Remove all elements from lst1 that are present in lst2.

    Parameters:
        lst1 (list): The list to be modified in place or returned as a new list.
        lst2 (list): The list containing elements to remove.

    Returns:
        list: A new list with elements removed, or modifies lst1 in place if specified.
    """
    result = [item for item in lst1 if item not in lst2]
    return result

assert remove_elements([1,2,3,4,5,6,7,8,9,10],[2,4,6,8])==[1, 3, 5, 7, 9, 10]
assert remove_elements([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],[1, 3, 5, 7])==[2, 4, 6, 8, 9, 10]
assert remove_elements([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],[5,7])==[1, 2, 3, 4, 6, 8, 9, 10]