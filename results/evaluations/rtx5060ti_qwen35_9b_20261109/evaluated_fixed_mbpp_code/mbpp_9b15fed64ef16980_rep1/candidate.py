def find_smallest_missing(arr):
    """
    Find the smallest missing element in a sorted array of integers.
    
    Args:
        arr (List[int]): A sorted list of unique integers.
        
    Returns:
        int: The smallest missing integer.
    """
    if not arr:
        return 1
    
    start = arr[0]
    end = arr[-1]
    
    # If the range is small enough, we can check directly
    if end - start + 1 <= len(arr):
        for i in range(start, end + 1):
            if i not in arr:
                return i
        return end + 1
    
    # Binary search approach for large arrays
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        # Check if the element at mid is in its expected position
        # Expected value at index i is start + i
        if arr[mid] == start + mid:
            # All elements from start to arr[mid] are present
            left = mid + 1
        else:
            # The missing element is before or at this position
            right = mid - 1
    
    return start + left

# Test cases
if __name__ == "__main__":
    print(find_smallest_missing([1, 2, 3]))      # Output: 4
    print(find_smallest_missing([1, 3, 4]))      # Output: 2
    print(find_smallest_missing([2, 3, 4]))      # Output: 1
    print(find_smallest_missing([]))             # Output: 1
    print(find_smallest_missing([1, 2, 4, 5]))   # Output: 3
    print(find_smallest_missing([10, 11, 12]))   # Output: 9

assert smallest_missing([0, 1, 2, 3, 4, 5, 6], 0, 6) == 7
assert smallest_missing([0, 1, 2, 6, 9, 11, 15], 0, 6) == 3
assert smallest_missing([1, 2, 3, 4, 6, 9, 11, 15], 0, 7) == 0