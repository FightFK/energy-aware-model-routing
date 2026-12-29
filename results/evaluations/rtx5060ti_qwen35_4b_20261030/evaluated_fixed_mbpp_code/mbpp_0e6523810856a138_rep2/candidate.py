def find_min_in_rotated_sorted_array(nums):
    """
    Finds the minimum element in a sorted and rotated array using binary search.
    
    Args:
        nums (List[int]): A non-empty list of integers representing a sorted and rotated array.
        
    Returns:
        int: The minimum element in the array.
    """
    if not nums:
        raise ValueError("Input array cannot be empty.")

    left, right = 0, len(nums) - 1

    # If the array is not rotated (i.e., already sorted), return the first element
    if nums[left] < nums[right]:
        return nums[left]

    while left < right:
        mid = (left + right) // 2

        # If the middle element is greater than the rightmost element,
        # the minimum must be in the right half.
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            # Otherwise, the minimum is in the left half (including mid).
            right = mid

    return nums[left]

assert find_Min([1,2,3,4,5],0,4) == 1
assert find_Min([4,6,8],0,2) == 4
assert find_Min([2,3,5,7,9],0,4) == 2