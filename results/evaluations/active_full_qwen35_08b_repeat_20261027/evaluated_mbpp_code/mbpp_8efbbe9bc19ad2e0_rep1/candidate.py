def positive_numbers_in_list(numbers):
    """
    Returns a new list containing only positive integers from the input list.
    
    Parameters:
        numbers (list of int): The input list of integers.
        
    Returns:
        list of int: A new list with only positive integers.
    """
    return [num for num in numbers if num > 0]

assert pos_nos([-1,-2,1,2]) == 1,2
assert pos_nos([3,4,-5]) == 3,4
assert pos_nos([-2,-3,1]) == 1