def find_nested_elements(list1, list2):
    """
    Finds elements present in both list1 and list2, handling nested lists recursively.
    
    Args:
        list1 (list): First list to compare.
        list2 (list): Second list to compare.
        
    Returns:
        list: A list of unique elements found in both lists.
    """
    def flatten(lst):
        result = []
        for item in lst:
            if isinstance(item, list):
                result.extend(flatten(item))
            else:
                result.append(item)
        return result

    flattened1 = set(flatten(list1))
    flattened2 = set(flatten(list2))
    
    common_elements = flattened1.intersection(flattened2)
    return list(common_elements)

assert intersection_nested_lists( [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],[[12, 18, 23, 25, 45], [7, 11, 19, 24, 28], [1, 5, 8, 18, 15, 16]])==[[12], [7, 11], [1, 5, 8]]
assert intersection_nested_lists([[2, 3, 1], [4, 5], [6, 8]], [[4, 5], [6, 8]])==[[], []]
assert intersection_nested_lists(['john','amal','joel','george'],[['john'],['jack','john','mary'],['howard','john'],['jude']])==[['john'], ['john'], ['john'], []]