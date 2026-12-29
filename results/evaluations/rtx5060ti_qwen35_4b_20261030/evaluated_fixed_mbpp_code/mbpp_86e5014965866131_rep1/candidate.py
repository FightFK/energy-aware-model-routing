def find_missing_number(sorted_array):
    """
    Finds the first missing positive integer in a sorted array of non-negative integers.
    
    Args:
        sorted_array (list): A list of non-negative integers, assumed to be sorted in ascending order.
        
    Returns:
        int: The smallest missing non-negative integer.
    """
    n = len(sorted_array)
    
    # If the first element is greater than 0, then 0 is missing
    if sorted_array[0] > 0:
        return 0
    
    # Iterate through the array to find the gap
    for i in range(n):
        expected = i + 1
        if sorted_array[i] != expected:
            return expected
    
    # If no gap is found, the missing number is n (since we expect numbers from 0 to n-1)
    return n

# Example usage:
# print(find_missing_number([0, 1, 2]))       # Output: 3
# print(find_missing_number([0, 1, 3]))       # Output: 2
# print(find_missing_number([1, 2, 4]))       # Output: 0 (if we consider non-negative)

assert find_missing([1,2,3,5],4) == 4
assert find_missing([1,3,4,5],4) == 2
assert find_missing([1,2,3,5,6,7],5) == 4