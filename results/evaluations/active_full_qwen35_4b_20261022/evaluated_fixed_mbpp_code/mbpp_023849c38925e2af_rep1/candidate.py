def smallest_range(nums):
    """
    Find the smallest range that includes at least one element from each of the given arrays.
    
    Args:
        nums (List[List[int]]): A list of lists containing integers.
        
    Returns:
        List[int]: The smallest range [min_val, max_val] as a list of two integers.
    """
    if not nums:
        return []

    # Create a min-heap to keep track of the current minimum element across all arrays
    import heapq
    
    heap = []
    min_val = float('inf')
    max_val = float('-inf')
    
    # Initialize the heap with the first element from each array
    for i, arr in enumerate(nums):
        if not arr:
            return []  # Handle empty arrays case
        heapq.heappush(heap, (arr[0], i, 0))
        min_val = min(min_val, arr[0])
        max_val = max(max_val, arr[0])
    
    smallest_range = [min_val, max_val]
    
    while heap:
        current_min, array_idx, element_idx = heapq.heappop(heap)
        
        # Update the smallest range found so far
        if max_val - current_min < (smallest_range[1] - smallest_range[0]):
            smallest_range = [current_min, max_val]
        
        # Move to the next element in the same array
        if element_idx + 1 < len(nums[array_idx]):
            next_val = nums[array_idx][element_idx + 1]
            heapq.heappush(heap, (next_val, array_idx, element_idx + 1))
            max_val = max(max_val, next_val)
        else:
            # If we've exhausted an array, break the loop
            break
    
    return smallest_range

assert find_minimum_range([[3, 6, 8, 10, 15], [1, 5, 12], [4, 8, 15, 16], [2, 6]]) == (4, 6)
assert find_minimum_range([[ 2, 3, 4, 8, 10, 15 ], [1, 5, 12], [7, 8, 15, 16], [3, 6]]) == (4, 7)
assert find_minimum_range([[4, 7, 9, 11, 16], [2, 6, 13], [5, 9, 16, 17], [3, 7]]) == (5, 7)