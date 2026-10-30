def max_frequency(arr):
    """
    Find the frequency of the largest value in a given list of integers.
    
    Parameters:
        arr (list[int]): A list of integers.
        
    Returns:
        int: The count of the maximum element in the list.
    """
    if not arr:
        return 0
    
    max_val = max(arr)
    return arr.count(max_val)

assert frequency_Of_Largest(5,[1,2,3,4,4]) == 2
assert frequency_Of_Largest(3,[5,6,5]) == 1
assert frequency_Of_Largest(4,[2,7,7,7]) == 3