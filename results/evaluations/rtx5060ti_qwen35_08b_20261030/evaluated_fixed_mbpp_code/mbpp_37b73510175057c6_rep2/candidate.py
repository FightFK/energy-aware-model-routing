def min_frequency(arr):
    """
    Find the frequency of the smallest value in a given list of integers.
    
    Parameters:
        arr (list[int]): A list of integers.
        
    Returns:
        int: The count of the minimum element in the list.
    """
    if not arr:
        return 0
    
    min_val = min(arr)
    return arr.count(min_val)

assert frequency_Of_Smallest(5,[1,2,3,4,3]) == 1
assert frequency_Of_Smallest(7,[3,1,2,5,6,2,3]) == 1
assert frequency_Of_Smallest(7,[3,3,6,3,7,4,9]) == 3