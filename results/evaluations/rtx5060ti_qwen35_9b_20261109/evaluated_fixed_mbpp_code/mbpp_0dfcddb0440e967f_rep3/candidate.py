def count_sublists_with_element(nested_list, target):
    """
    Counts the number of sublists in a nested list that contain a particular element.
    
    Args:
        nested_list (list): A list of lists.
        target: The element to search for within the sublists.
        
    Returns:
        int: The count of sublists containing the target element.
    """
    count = 0
    for sublist in nested_list:
        if target in sublist:
            count += 1
    return count

# Example usage:
if __name__ == "__main__":
    data = [[1, 2], [3, 4], [5, 6], [7, 8]]
    print(count_sublists_with_element(data, 2))  # Output: 1
    print(count_sublists_with_element(data, 9))  # Output: 0

assert count_element_in_list([[1, 3], [5, 7], [1, 11], [1, 15, 7]],1)==3
assert count_element_in_list([['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']],'A')==3
assert count_element_in_list([['A', 'B'], ['A', 'C'], ['A', 'D', 'E'], ['B', 'C', 'D']],'E')==1