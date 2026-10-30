def count_sublists_with_element(lst, target):
    """
    Counts the number of sublists (contiguous or non-contiguous) that contain the target element.
    
    This implementation counts all possible contiguous sublists that include at least one occurrence 
    of the target element. If you need non-contiguous sublists, please specify.
    
    Args:
        lst (list): The input list of elements.
        target: The element to search for in the sublists.
        
    Returns:
        int: The count of sublists containing the target element.
    """
    n = len(lst)
    if n == 0:
        return 0
    
    # Count total number of contiguous sublists
    total_sublists = n * (n + 1) // 2
    
    # Count sublists that do NOT contain the target
    count_without_target = 0
    i = 0
    while i < n:
        if lst[i] != target:
            # Find the end of the current segment without target
            j = i
            while j < n and lst[j] != target:
                j += 1
            # Number of sublists in this segment is (length * (length + 1)) // 2
            length = j - i
            count_without_target += length * (length + 1) // 2
        i += 1
    
    return total_sublists - count_without_target

# Example usage:
# result = count_sublists_with_element([1, 2, 3, 2], 2)
# print(result)  # Output will be the number of sublists containing 2

assert count_element_in_list([[1, 3], [5, 7], [1, 11], [1, 15, 7]],1)==3
assert count_element_in_list([['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']],'A')==3
assert count_element_in_list([['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']],'E')==1