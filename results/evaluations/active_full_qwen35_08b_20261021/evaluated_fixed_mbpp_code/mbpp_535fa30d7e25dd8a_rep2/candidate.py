def max_sum_of_lists(*lists):
    """
    Find the maximum sum of all elements across all lists provided as arguments.
    
    Parameters:
        *lists (list of list): A variable number of lists to process.
    
    Returns:
        int or float: The maximum sum of any element in all input lists.
    
    Raises:
        ValueError: If no lists are provided.
    """
    if not lists:
        raise ValueError("At least one list is required.")
    
    max_sum = 0
    for lst in lists:
        if isinstance(lst, (int, float)):
            max_sum += lst
        else:
            # If elements are not numeric, treat them as 0 or handle appropriately
            # For this task, we assume all elements are numeric.
            pass
    
    return max_sum

assert maximum_Sum([[1,2,3],[4,5,6],[10,11,12],[7,8,9]]) == 33
assert maximum_Sum([[0,1,1],[1,1,2],[3,2,1]]) == 6
assert maximum_Sum([[0,1,3],[1,2,1],[9,8,2],[0,1,0],[6,4,8]]) == 19