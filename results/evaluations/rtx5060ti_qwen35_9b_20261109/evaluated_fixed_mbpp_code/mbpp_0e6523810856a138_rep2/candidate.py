def find_min_in_rotated_sorted_array(nums):
    """
    Finds the minimum element in a sorted and rotated array using binary search.
    
    Args:
        nums (List[int]): A list of integers representing a sorted array that has been rotated.
        
    Returns:
        int: The minimum element in the array.
        
    Raises:
        ValueError: If the input list is empty.
    """
    if not nums:
        raise ValueError("Input list cannot be empty.")

    left, right = 0, len(nums) - 1

    # If the array is not rotated (i.e., already sorted), return the first element
    if nums[left] <= nums[right]:
        return nums[left]

    while left < right:
        mid = (left + right) // 2

        # If mid element is greater than the rightmost element,
        # the minimum must be in the right part of the array.
        if nums[mid] > nums[right]:
            left = mid + 1
        # If mid element is less than or equal to the rightmost element,
        # the minimum could be at mid or in the left part.
        else:
            right = mid

    # When left == right, we found the minimum element
    return nums[left]


# Example usage:
if __name__ == "__main__":
    arr1 = [4, 5, 6, 7, 0, 1, 2]
    arr2 = [3, 1, 2]
    arr3 = [1, 2, 3]

    print(find_min_in_rotated_sorted_array(arr1))  # Output: 0
    print(find_min_in_rotated_sorted_array(arr2))  # Output: 1
    print(find_min_in_rotated_sorted_array(arr3))  # Output: 1

assert find_Min([1,2,3,4,5],0,4) == 1
assert find_Min([4,6,8],0,2) == 4
assert find_Min([2,3,5,7,9],0,4) == 2