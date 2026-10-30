def count_pairs_with_diff_k(arr, k):
    """
    Count all distinct pairs (i, j) such that i < j and arr[i] - arr[j] == k.
    
    Args:
        arr (list of int): Input array of integers.
        k (int): Target difference value.
    
    Returns:
        int: Number of distinct pairs with difference k.
    """
    if not arr or k == 0:
        return 0

    count = 0
    seen = {}  # Maps value -> index

    for i, val in enumerate(arr):
        target = val - k
        if target in seen:
            count += seen[target]
        
        if val in seen:
            del seen[val]
        else:
            seen[val] = i

    return count

assert count_pairs([1, 5, 3, 4, 2], 5, 3) == 2
assert count_pairs([8, 12, 16, 4, 0, 20], 6, 4) == 5
assert count_pairs([2, 4, 1, 3, 4], 5, 2) == 3