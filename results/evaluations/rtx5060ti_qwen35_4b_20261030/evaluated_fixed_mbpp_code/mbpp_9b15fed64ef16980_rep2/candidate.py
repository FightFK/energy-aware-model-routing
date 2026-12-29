def find_smallest_missing_element(arr):
    """
    Finds the smallest missing element in a sorted array of integers.
    
    Args:
        arr (list): A sorted list of integers.
        
    Returns:
        int: The smallest missing integer from the sequence starting at 0.
    """
    n = len(arr)
    
    # If the first element is greater than 0, then 0 is missing
    if arr[0] > 0:
        return 0
    
    # Iterate through the array to find the first gap
    for i in range(n - 1):
        if arr[i + 1] != arr[i] + 1:
            return arr[i] + 1
    
    # If no gap is found, check if the last element is less than n
    # (meaning n is missing)
    return n + 1 if arr[-1] < n else arr[-1] + 1

# Example usage:
# print(find_smallest_missing_element([1, 2, 3, 4]))  # Output: 5
# print(find_smallest_missing_element([0, 1, 2, 4]))  # Output: 3
# print(find_smallest_missing_element([0, 1, 2, 3]))  # Output: 4

assert smallest_missing([0, 1, 2, 3, 4, 5, 6], 0, 6) == 7
assert smallest_missing([0, 1, 2, 6, 9, 11, 15], 0, 6) == 3
assert smallest_missing([1, 2, 3, 4, 6, 9, 11, 15], 0, 7) == 0