def find_nested_elements(list1, list2):
    """
    Finds elements from list1 that are also present in list2, 
    including nested lists (by value comparison).
    
    Args:
        list1 (list): The first list to search within.
        list2 (list): The second list to compare against.
        
    Returns:
        list: A list of elements from list1 that are found in list2.
    """
    result = []
    for item in list1:
        if item in list2:
            result.append(item)
    return result

# Example usage:
if __name__ == "__main__":
    a = [1, 2, [3, 4], 5]
    b = [6, [3, 4], 7, 8]
    print(find_nested_elements(a, b))  # Output: [[3, 4]]

assert intersection_nested_lists( [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],[[12, 18, 23, 25, 45], [7, 11, 19, 24, 28], [1, 5, 8, 18, 15, 16]])==[[12], [7, 11], [1, 5, 8]]
assert intersection_nested_lists([[2, 3, 1], [4, 5], [6, 8]], [[4, 5], [6, 8]])==[[], []]
assert intersection_nested_lists(['john','amal','joel','george'],[['john'],['jack','john','mary'],['howard','john'],['jude']])==[['john'], ['john'], ['john'], []]