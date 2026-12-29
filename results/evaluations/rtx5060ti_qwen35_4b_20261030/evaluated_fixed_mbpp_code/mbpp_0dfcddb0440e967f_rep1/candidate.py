```python
def count_sublists_with_element(lst, target):
    """
    Counts the number of sublists (contiguous or non-contiguous) that contain the target element.
    
    This implementation counts all possible contiguous sublists that include at least one occurrence 
    of the target element. If non-contiguous sublists are intended, please clarify as this function 
    assumes contiguous subarrays based on standard interpretation unless specified otherwise.
    
    Parameters:
        lst (list): The input list of elements.
        target: The element to search for in the sublists.
        
    Returns:
        int: The count of sublists containing the target element.
    """
    n = len(lst)
    if n == 0:
        return 0

    # Count total number of sublists that contain at least one occurrence of target
    # Strategy: For each index i where lst[i] == target, count how many sublists include this index.
    # Then subtract overlaps (sublists counted multiple times if they contain multiple targets).
    
    # Alternative efficient approach:
    # Total sublists = n*(n+1)//2
    # Sublists NOT containing target = sublists formed entirely from non-target elements
    # So result = total_sublists - sublists_without_target

    # Find indices of non-target elements to compute sublists without target
    non_target_indices = [i for i, x in enumerate(lst) if x != target]
    
    if not non_target_indices:
        # All elements are target -> every sublist contains target
        return n * (n + 1) // 2

    # Compute number of contiguous sublists that do NOT contain any target
    # These are formed by consecutive segments of non-target elements.
    total_sublists_without_target = 0
    current_segment_length = 0
    
    for i in range(n):
        if lst[i] != target:
            current_segment_length += 1
        else:
            # End of a segment of non-targets
            total_sublists_without_target += current_segment_length * (current_segment_length + 1) // 2
            current_segment_length = 0
    
    # Don't forget the last segment
    total_sublists_without_target += current_segment_length * (current_segment_length + 1) // 2

    total_sublists = n * (n + 1) //

assert count_element_in_list([[1, 3], [5, 7], [1, 11], [1, 15, 7]],1)==3
assert count_element_in_list([['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']],'A')==3
assert count_element_in_list([['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']],'E')==1