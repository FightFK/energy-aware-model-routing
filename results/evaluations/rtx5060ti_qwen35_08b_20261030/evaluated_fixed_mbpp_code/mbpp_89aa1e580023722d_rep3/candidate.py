def triplets_with_sum(arr):
    """
    Find all unique triplets in the array that sum up to zero.
    
    Args:
        arr (list[int]): List of integers
        
    Returns:
        list[list[int]]: List of lists, where each inner list is a triplet 
                         that sums to zero.
    """
    if not arr or len(arr) < 3:
        return []
    
    # Sort the array for efficient two-pointer approach
    sorted_arr = sorted(arr)
    
    result = []
    n = len(sorted_arr)
    
    for i in range(n - 2):
        # Skip if current element can form a triplet with itself (e.g., [1, 1, 0])
        if i > 0 and sorted_arr[i] == sorted_arr[i - 1]:
            continue
        
        left = i + 1
        right = n - 1
        
        while left < right:
            current_sum = sorted_arr[i] + sorted_arr[left] + sorted_arr[right]
            
            if current_sum == 0:
                # Found a valid triplet, collect it and move pointers
                result.append([sorted_arr[i], sorted_arr[left], sorted_arr[right]])
                left += 1
                right -= 1
            elif current_sum < 0:
                # Need larger sum, increase the right element
                right -= 1
            else:
                # Sum is too large, decrease the left element
                left += 1
    
    return result

assert check_triplet([2, 7, 4, 0, 9, 5, 1, 3], 8, 6, 0) == True
assert check_triplet([1, 4, 5, 6, 7, 8, 5, 9], 8, 6, 0) == False
assert check_triplet([10, 4, 2, 3, 5], 5, 15, 0) == True