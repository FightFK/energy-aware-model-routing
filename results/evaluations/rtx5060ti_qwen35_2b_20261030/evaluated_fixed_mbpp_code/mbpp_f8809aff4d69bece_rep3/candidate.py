def count_inversions(t):
    """
    Count the number of inversions in a list/tuple.
    
    An inversion is a pair (i, j) such that i < j and t[i] > t[j].
    
    Args:
        t: A tuple or list of comparable elements.
        
    Returns:
        int: The total number of inversions.
    """
    if not isinstance(t, (list, tuple)):
        raise TypeError("Input must be a list or tuple.")
    
    n = len(t)
    if n == 0:
        return 0
    
    # Merge sort based inversion counting
    def merge_and_count(arr):
        if len(arr) <= 1:
            return arr, 0
        
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]
        
        left_sorted, left_inv = merge_and_count(left)
        right_sorted, right_inv = merge_and_count(right)
        
        merged = []
        i = j = inv = 0
        
        while i < len(left_sorted) and j < len(right_sorted):
            if left_sorted[i] <= right_sorted[j]:
                merged.append(left_sorted[i])
                i += 1
            else:
                merged.append(right_sorted[j])
                j += 1
                inv += (len(left_sorted) - i)
        
        merged.extend(left_sorted[i:])
        merged.extend(right_sorted[j:])
        
        return merged, left_inv + right_inv + inv
    
    arr = t.copy()
    _, total_inversions = merge_and_count(arr)
    return total_inversions

assert inversion_elements((7, 8, 9, 1, 10, 7)) == (-8, -9, -10, -2, -11, -8)
assert inversion_elements((2, 4, 5, 6, 1, 7)) == (-3, -5, -6, -7, -2, -8)
assert inversion_elements((8, 9, 11, 14, 12, 13)) == (-9, -10, -12, -15, -13, -14)