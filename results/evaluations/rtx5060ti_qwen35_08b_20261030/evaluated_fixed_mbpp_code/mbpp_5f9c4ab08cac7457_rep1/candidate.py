def is_all_elements_in_tuple(lst, k):
    """
    Check if the given list contains exactly k elements.
    
    Parameters:
        lst (list): The input list to check.
        k (int): The number of elements to count.
    
    Returns:
        bool: True if the list has exactly k elements, False otherwise.
    """
    return len(lst) == k

assert check_k_elements([(4, 4), (4, 4, 4), (4, 4), (4, 4, 4, 4), (4, )], 4) == True
assert check_k_elements([(7, 7, 7), (7, 7)], 7) == True
assert check_k_elements([(9, 9), (9, 9, 9, 9)], 7) == False