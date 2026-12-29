import heapq

def smallest_range(arrays):
    """
    Find the smallest range that includes at least one element from each of the given arrays.
    
    Args:
        arrays (List[List[int]]): A list of sorted lists of integers.
        
    Returns:
        List[int]: The smallest range [start, end] as a list of two integers.
    """
    if not arrays or any(len(arr) == 0 for arr in arrays):
        return []

    # Min-heap to store (value, array_index, element_index)
    min_heap = []
    
    # Initialize heap with the first element from each array
    current_max = float('-inf')
    for i, arr in enumerate(arrays):
        if not arr:
            return []
        val = arr[0]
        heapq.heappush(min_heap, (val, i, 0))
        current_max = max(current_max, val)

    smallest_range_start = min_heap[0][0]
    smallest_range_end = current_max
    range_size = smallest_range_end - smallest_range_start

    while True:
        # Pop the smallest element from the heap
        val, arr_idx, elem_idx = heapq.heappop(min_heap)

        # Check if we found a smaller range
        new_range_size = current_max - val
        if new_range_size < range_size:
            range_size = new_range_size
            smallest_range_start = val
            smallest_range_end = current_max

        # If any array is exhausted, we can't form a valid range anymore
        if elem_idx + 1 >= len(arrays[arr_idx]):
            break

        # Push the next element from the same array into the heap
        next_val = arrays[arr_idx][elem_idx + 1]
        heapq.heappush(min_heap, (next_val, arr_idx, elem_idx + 1))
        current_max = max(current_max, next_val)

    return [smallest_range_start, smallest_range_end]

assert find_minimum_range([[3, 6, 8, 10, 15], [1, 5, 12], [4, 8, 15, 16], [2, 6]]) == (4, 6)
assert find_minimum_range([[ 2, 3, 4, 8, 10, 15 ], [1, 5, 12], [7, 8, 15, 16], [3, 6]]) == (4, 7)
assert find_minimum_range([[4, 7, 9, 11, 16], [2, 6, 13], [5, 9, 16, 17], [3, 7]]) == (5, 7)