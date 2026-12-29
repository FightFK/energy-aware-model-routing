def find_max_length_list_of_lists(list_of_lists):
    """
    Finds the inner list with the maximum length from a list of lists.
    
    Parameters:
    list_of_lists (list): A list containing multiple lists
    
    Returns:
    list: The inner list with the maximum length, or an empty list if input is empty
    """
    if not list_of_lists:
        return []
    
    max_length = -1
    max_list = []
    
    for lst in list_of_lists:
        if len(lst) > max_length:
            max_length = len(lst)
            max_list = lst
            
    return max_list

# Example usage:
# data = [[1, 2], [3, 4, 5], [6], [7, 8, 9, 10]]
# result = find_max_length_list_of_lists(data)
# print(result)  # Output: [7, 8, 9, 10]

assert max_length([[0], [1, 3], [5, 7], [9, 11], [13, 15, 17]])==(3, [13, 15, 17])
assert max_length([[1], [5, 7], [10, 12, 14,15]])==(4, [10, 12, 14,15])
assert max_length([[5], [15,20,25]])==(3, [15,20,25])