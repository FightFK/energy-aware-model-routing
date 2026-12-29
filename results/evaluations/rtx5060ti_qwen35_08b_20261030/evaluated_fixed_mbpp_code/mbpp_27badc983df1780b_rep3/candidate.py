def max_indices(arr):
    """
    Find all indices where the maximum value occurs in a list.
    
    Parameters:
        arr (list): A list of integers or comparable elements.
    
    Returns:
        list: A list containing the index positions of the maximum values.
    """
    if not arr:
        return []
    
    max_value = max(arr)
    max_indices = [i for i, val in enumerate(arr) if val == max_value]
    return max_indices

assert position_max([12,33,23,10,67,89,45,667,23,12,11,10,54])==[7]
assert position_max([1,2,2,2,4,4,4,5,5,5,5])==[7,8,9,10]
assert position_max([2,1,5,6,8,3,4,9,10,11,8,12])==[11]