def count_sublists_with_element(lst, target):
    """
    Count the number of sublists in lst that contain the target element.
    
    Parameters:
    lst (list): The list to analyze
    target (any): The element to search for
    
    Returns:
    int: Number of sublists containing the target element
    """
    count = 0
    n = len(lst)
    
    # Iterate through all possible starting positions
    for i in range(n):
        # Check if the sublist from index i to end contains the target
        is_sublist_with_target = False
        for j in range(i, n):
            if lst[j] == target:
                is_sublist_with_target = True
                break
        
        if is_sublist_with_target:
            count += 1
    
    return count

assert count_element_in_list([[1, 3], [5, 7], [1, 11], [1, 15, 7]],1)==3
assert count_element_in_list([['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']],'A')==3
assert count_element_in_list([['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']],'E')==1