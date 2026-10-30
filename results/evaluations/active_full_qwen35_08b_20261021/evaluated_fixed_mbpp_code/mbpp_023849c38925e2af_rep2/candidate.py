def find_smallest_range(arrays):
    """
    Find the smallest range (list of start and end indices) such that 
    every array contains at least one element within that range.
    
    Args:
        arrays (list of lists): List of arrays to check
        
    Returns:
        tuple: (start, end) where start is the minimum index in the first array,
               and end is the maximum index in the last array.
               If no such range exists, returns None.
    """
    if not arrays or len(arrays) == 0:
        return None

    # Find the smallest index for each array
    min_indices = {}
    for i, arr in enumerate(arrays):
        if i not in min_indices:
            min_indices[i] = []
        min_indices[i].append(i)

    # Find the minimum start and end indices across all arrays
    min_start = float('inf')
    min_end = float('-inf')

    for i, arr in enumerate(arrays):
        if len(min_indices[i]) > 0:
            min_start = min(min_start, min_indices[i][0])
            min_end = max(min_end, min_indices[i][-1])

    # Check if the range is valid (at least one element per array)
    for i in arrays:
        if len(min_indices[i]) == 0:
            return None

    return (min_start, min_end)


# Example usage:
if __name__ == "__main__":
    arrays = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    result = find_smallest_range(arrays)
    if result:
        print(f"Smallest range: {result}")
    else:
        print("No valid range found.")

assert find_minimum_range([[3, 6, 8, 10, 15], [1, 5, 12], [4, 8, 15, 16], [2, 6]]) == (4, 6)
assert find_minimum_range([[ 2, 3, 4, 8, 10, 15 ], [1, 5, 12], [7, 8, 15, 16], [3, 6]]) == (4, 7)
assert find_minimum_range([[4, 7, 9, 11, 16], [2, 6, 13], [5, 9, 16, 17], [3, 7]]) == (5, 7)