def count_inversions(t):
    """
    Count the number of inversions in a list of integers.
    
    An inversion is a pair (i, j) such that i < j and t[i] > t[j].
    
    Args:
        t: A list of comparable elements (e.g., integers).
        
    Returns:
        The total number of inversions in the list.
    """
    n = len(t)
    if n == 0:
        return 0
    
    # Merge sort based inversion counting
    def merge_and_count(arr, temp, left, right):
        i = left
        j = right + 1
        count = 0
        
        while i <= right and j <= right:
            if arr[i] <= arr[j]:
                i += 1
            else:
                # All elements from i to right are greater than arr[j]
                count += (right - i + 1)
                j += 1
            
            temp[i] = arr[i]
            temp[j] = arr[j]
        
        while i <= right:
            temp[i] = arr[i]
            i += 1
        
        while j <= right:
            temp[j] = arr[j]
            j += 1
        
        for k in range(left, right + 1):
            arr[k] = temp[k]
            
        return count

    def merge_sort_and_count(arr, temp, left, right):
        if left >= right:
            return 0
        
        mid = (left + right) // 2
        inv_left = merge_sort_and_count(arr, temp, left, mid)
        inv_right = merge_sort_and_count(arr, temp, mid + 1, right)
        inv_cross = merge_and_count(arr, temp, left, right)
        
        return inv_left + inv_right + inv_cross

    n = len(t)
    if n == 0:
        return 0
    
    temp = [0] * n
    return merge_sort_and_count(t, temp, 0, n - 1)

assert inversion_elements((7, 8, 9, 1, 10, 7)) == (-8, -9, -10, -2, -11, -8)
assert inversion_elements((2, 4, 5, 6, 1, 7)) == (-3, -5, -6, -7, -2, -8)
assert inversion_elements((8, 9, 11, 14, 12, 13)) == (-9, -10, -12, -15, -13, -14)