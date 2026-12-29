def find_pairs_with_diff_k(arr, k):
    """
    Counts all distinct pairs (a, b) in arr such that |a - b| == k.
    
    Args:
        arr (List[int]): Input list of integers.
        k (int): Target difference between pair elements.
        
    Returns:
        int: Number of distinct pairs with absolute difference equal to k.
    """
    if k < 0:
        return 0
    
    seen = set()
    count = 0
    
    for num in arr:
        # Check for (num - k) and (num + k)
        if (num - k) in seen:
            count += 1
        if (num + k) in seen:
            count += 1
        
        seen.add(num)
    
    return count

assert count_pairs([1, 5, 3, 4, 2], 5, 3) == 2
assert count_pairs([8, 12, 16, 4, 0, 20], 6, 4) == 5
assert count_pairs([2, 4, 1, 3, 4], 5, 2) == 3