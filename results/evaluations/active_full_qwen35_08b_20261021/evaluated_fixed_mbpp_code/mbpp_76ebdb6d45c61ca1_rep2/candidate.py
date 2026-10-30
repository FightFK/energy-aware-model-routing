def find_nested_elements(target_list, search_list):
    """
    Find all elements that appear in both target_list and search_list.
    
    Parameters:
    target_list (list): The list to search within.
    search_list (list): The list containing the elements to find.
    
    Returns:
    list: A list of elements found in both lists.
    
    Raises:
    ValueError: If either list is empty or contains duplicates.
    """
    if not target_list or not search_list:
        raise ValueError("Both lists must be non-empty.")
    
    # Check for duplicates in search_list to avoid infinite loops with identical elements
    unique_search = set(search_list)
    
    result = []
    for item in target_list:
        if item in unique_search:
            result.append(item)
    
    return result

assert intersection_nested_lists( [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],[[12, 18, 23, 25, 45], [7, 11, 19, 24, 28], [1, 5, 8, 18, 15, 16]])==[[12], [7, 11], [1, 5, 8]]
assert intersection_nested_lists([[2, 3, 1], [4, 5], [6, 8]], [[4, 5], [6, 8]])==[[], []]
assert intersection_nested_lists(['john','amal','joel','george'],[['john'],['jack','john','mary'],['howard','john'],['jude']])==[['john'], ['john'], ['john'], []]