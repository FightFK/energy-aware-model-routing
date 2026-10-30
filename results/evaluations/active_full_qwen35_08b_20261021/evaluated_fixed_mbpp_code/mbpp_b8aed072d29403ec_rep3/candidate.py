def count_distinct_pairs(arr, k):
    """
    Count all distinct pairs (i, j) such that |arr[i] - arr[j]| == k.
    
    Parameters:
        arr (list[int]): Input array of integers.
        k (int): Difference to match.
    
    Returns:
        int: Number of distinct pairs with difference k.
    """
    n = len(arr)
    count = 0

    # Use a dictionary to store frequency of each element
    freq = {}

    for x in arr:
        if x in freq:
            count += freq[x]
        else:
            freq[x] = 1

    # Iterate through the dictionary keys (elements)
    for x in freq:
        diff = abs(x - k)
        if diff == k:
            count += freq[x]

    return count

assert count_pairs([1, 5, 3, 4, 2], 5, 3) == 2
assert count_pairs([8, 12, 16, 4, 0, 20], 6, 4) == 5
assert count_pairs([2, 4, 1, 3, 4], 5, 2) == 3