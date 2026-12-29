def count_sublists_with_element(sublist_list, target):
    """
    Count the number of sublists in sublist_list that contain a particular element.

    Parameters:
        sublist_list (list of lists): The list of sublists to check.
        target (any): The element to search for within each sublist.

    Returns:
        int: The count of sublists containing the target element.
    """
    count = 0
    for sublist in sublist_list:
        if target in sublist:
            count += 1
    return count

assert count_element_in_list([[1, 3], [5, 7], [1, 11], [1, 15, 7]],1)==3
assert count_element_in_list([['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']],'A')==3
assert count_element_in_list([['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']],'E')==1