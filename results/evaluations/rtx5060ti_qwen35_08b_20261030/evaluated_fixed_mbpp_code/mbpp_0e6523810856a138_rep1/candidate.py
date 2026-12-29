def min_element_in_sorted_rotated(arr):
    """
    Find the minimum element in a sorted and rotated array.
    
    Args:
        arr (list[int]): A list of integers that is either sorted or rotated.
        
    Returns:
        int: The minimum element in the array.
        
    Raises:
        ValueError: If the input is not a list of integers.
    """
    if not isinstance(arr, list):
        raise ValueError("Input must be a list of integers.")
    
    # Check if the array is already sorted
    if all(arr[i] <= arr[i+1] for i in range(len(arr)-1)):
        return arr[0]
    
    # Find the pivot point (where rotation occurs)
    left, right = 0, len(arr) - 1
    
    while left < right:
        mid = (left + right) // 2
        
        if arr[mid] > arr[right]:
            # The minimum must be in the right half
            left = mid + 1
        else:
            # Minimum is in the left half or at the pivot
            right = mid
    
    return arr[left]

assert find_Min([1,2,3,4,5],0,4) == 1
assert find_Min([4,6,8],0,2) == 4
assert find_Min([2,3,5,7,9],0,4) == 2