```python
def max_subseq_diff_length(arr):
    """
    Find the maximum length of a subsequence such that the absolute difference 
    between adjacent elements is maximized.

    A "subsequence" here means we can pick any elements from the array in their 
    original relative order, but not necessarily contiguous. The constraint is on 
    the differences between consecutive chosen elements.

    Args:
        arr (list of int or float): Input array.

    Returns:
        int: Maximum length of such a subsequence.
    """
    if not arr:
        return 0

    n = len(arr)
    # dp[i][j] would store the max length ending at index i with last element j,
    # but since we only care about adjacent differences and can skip elements,
    # a simpler greedy approach works: always extend the current chain if possible.
    # However, to be precise and avoid ambiguity, let's use dynamic programming:
    # dp[i] = max length of valid subsequence ending at index i (where last element is arr[i])
    # But we need to track the previous element's value to compute diff.

    # Alternative clear approach:
    # We want to find a sequence a[i1], a[i2], ..., a[ik] such that |a[j+1]-a[j]| is maximized,
    # and k is maximized.
    # This can be solved greedily with DP:
    # dp[i] = (max_len_ending_at_i, last_val)
    # But since we want to maximize length, and transitions are always +1 if valid,
    # we can just track the longest chain ending at each position.

    # Let's define:
    # best_len[i] = maximum length of a subsequence ending at index i (inclusive)
    # such that the last element is arr[i].
    # To compute this, we need to know what was the previous element in the optimal chain ending at i-1.
    # Actually, for any two indices j < i, if |arr[j] - arr[i]| is maximized compared to all k < i,
    # then we can extend that chain.

    # Simpler correct DP:
    # dp[i] = max length of a valid subsequence ending at index i (using arr[i] as last element)

assert max_len_sub([2, 5, 6, 3, 7, 6, 5, 8], 8) == 5
assert max_len_sub([-2, -1, 5, -1, 4, 0, 3], 7) == 4
assert max_len_sub([9, 11, 13, 15, 18], 5) == 1