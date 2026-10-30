def max_sum_of_lists(list_of_lists):
    """
    Returns the maximum sum of elements among all sublists in the given list of lists.
    
    Args:
        list_of_lists (list of list of int/float): Input list containing multiple sublists.
        
    Returns:
        int or float: The maximum sum found across all sublists.
        
    Raises:
        ValueError: If the input is empty or contains no valid sublists.
    """
    if not list_of_lists:
        raise ValueError("Input list of lists cannot be empty.")
    
    max_sum = float('-inf')
    
    for sublist in list_of_lists:
        current_sum = sum(sublist)
        if current_sum > max_sum:
            max_sum = current_sum
            
    return max_sum

assert maximum_Sum([[1,2,3],[4,5,6],[10,11,12],[7,8,9]]) == 33
assert maximum_Sum([[0,1,1],[1,1,2],[3,2,1]]) == 6
assert maximum_Sum([[0,1,3],[1,2,1],[9,8,2],[0,1,0],[6,4,8]]) == 19