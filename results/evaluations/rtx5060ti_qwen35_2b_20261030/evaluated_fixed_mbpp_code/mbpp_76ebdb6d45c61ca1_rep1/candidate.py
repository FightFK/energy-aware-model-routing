def find_nested_elements(nested_list, outer_list):
    """
    Find all elements from 'nested_list' that are also present in 'outer_list'.
    
    Parameters:
        nested_list (list): The list to search within.
        outer_list (list): The list containing the target elements.
    
    Returns:
        set: A set of elements found in both lists for efficient lookup.
    """
    return set(nested_list) & set(outer_list)

assert intersection_nested_lists( [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],[[12, 18, 23, 25, 45], [7, 11, 19, 24, 28], [1, 5, 8, 18, 15, 16]])==[[12], [7, 11], [1, 5, 8]]
assert intersection_nested_lists([[2, 3, 1], [4, 5], [6, 8]], [[4, 5], [6, 8]])==[[], []]
assert intersection_nested_lists(['john','amal','joel','george'],[['john'],['jack','john','mary'],['howard','john'],['jude']])==[['john'], ['john'], ['john'], []]